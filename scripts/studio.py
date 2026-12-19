"""Local, opt-in wardrobe and project preferences. No network access."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
from datetime import datetime, timezone


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--profile', default='default')
    sub = parser.add_subparsers(dest='action', required=True)
    add = sub.add_parser('add')
    add.add_argument('kind', choices=['outfit', 'prefer', 'avoid', 'review'])
    add.add_argument('note')
    add.add_argument('--image', type=Path)
    add.add_argument('--project')
    show = sub.add_parser('list')
    show.add_argument('--project')
    show.add_argument('--all', action='store_true')
    for cmd in ('forget', 'extract'):
        item = sub.add_parser(cmd)
        item.add_argument('id', type=int)
        if cmd == 'extract':
            item.add_argument('output', type=Path)
    args = parser.parse_args()
    if not re.fullmatch(r'[a-zA-Z0-9_-]{1,48}', args.profile):
        parser.error('Use a short profile name with letters, digits, _ or -')
    root = Path.home() / '.youyou-creator'
    db = root / (args.profile + '.sqlite3')
    if root.is_symlink() or db.is_symlink():
        parser.error('Refusing symlinked storage')
    if args.action != 'add' and not db.exists():
        if args.action == 'list':
            print('[]')
            return
        parser.error('Unknown profile')
    os.umask(0o077)
    root.mkdir(mode=0o700, exist_ok=True)
    with sqlite3.connect(db) as con:
        con.row_factory = sqlite3.Row
        con.execute('PRAGMA secure_delete=ON')
        con.execute('''CREATE TABLE IF NOT EXISTS entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT, kind TEXT, note TEXT,
            project TEXT, created TEXT, digest TEXT, image BLOB,
            UNIQUE(kind, note, project, digest))''')
        if args.action == 'add':
            if args.kind == 'outfit' and not args.image:
                parser.error('Outfit needs --image')
            if args.kind == 'review' and not args.project:
                parser.error('Review needs --project')
            if not args.note.strip():
                parser.error('Empty note')
            data = None
            digest = ''
            if args.image:
                from PIL import Image
                from io import BytesIO
                data = args.image.read_bytes()
                with Image.open(BytesIO(data)) as im:
                    im.load()
                digest = hashlib.sha256(data).hexdigest()
            key = (args.kind, args.note.strip(), args.project or '', digest)
            con.execute('''INSERT OR IGNORE INTO entries
                (kind,note,project,digest,created,image) VALUES(?,?,?,?,?,?)''',
                        (*key, datetime.now(timezone.utc).isoformat(), data))
            result = dict(con.execute('''SELECT id, digest FROM entries
                WHERE kind=? AND note=? AND project=? AND digest=?''', key).fetchone())
        elif args.action == 'list':
            result = [dict(row) for row in con.execute('''SELECT id,kind,note,
                project,created,digest FROM entries WHERE ? OR project=''
                OR project=? ORDER BY id DESC''', (args.all, args.project or ''))]
        elif args.action == 'extract':
            row = con.execute('SELECT image,digest FROM entries WHERE id=?',
                              (args.id,)).fetchone()
            if not row or not row['image']:
                parser.error('No image for this entry')
            if hashlib.sha256(row['image']).hexdigest() != row['digest']:
                parser.error('Image checksum mismatch')
            with args.output.open('xb') as out:
                out.write(row['image'])
            result = {'saved': str(args.output)}
        else:
            if not con.execute('DELETE FROM entries WHERE id=?', (args.id,)).rowcount:
                parser.error('Unknown entry')
            result = {'removed': args.id}
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    try:
        main()
    except (OSError, sqlite3.Error, ImportError, ValueError) as error:
        sys.exit(str(error))
