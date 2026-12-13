# IRW portfolio

[Live portfolio](https://isaac-rafimbi.vercel.app/) · [Online admin](https://isaac-rafimbi.vercel.app/admin/)

## Editing the live portfolio

Open the online admin from any device or double-click Edit.cmd on Windows. Sign in, choose a section, make changes and click **Save**. Changes are public on the next page load. No local server, Git push or Vercel deployment is required for content edits.

- **Profile** controls your introduction, photo, contact details and social links.
- **Skills and education**, **Experience** and **Projects** support ordering and visibility. Lower numbers appear first. Clear **Visible** to hide an entry. Save changes to the list after adjusting positions.
- Select **Featured** on a project for the wide layout. Use JPEG, PNG or WebP images up to 3 MB and 20 megapixels. The online editor stores resized WebP images in PostgreSQL.
- Use **View site** to check your changes. Use **Change password** in the admin to update your login.

The first sign-in uses a private activation file generated on the owner's computer. Its link expires after 24 hours or once the password is set. Never upload or share this file. The public site has no account registration.

## Development

The online database is separate from local SQLite. Edit-Offline.cmd opens a local sandbox at 127.0.0.1:8127. Publish.cmd is retired and opens the online dashboard to avoid overwriting Django with a static export. The root index.html is an older GitHub Pages snapshot.

Use Python 3.12 in a virtual environment and run these commands from the repository.

    python -m pip install -r requirements.txt
    python manage.py setup_editor
    python manage.py runserver 127.0.0.1:8127
    python manage.py test

## Production

Vercel runs Django using editor/wsgi.py. Neon PostgreSQL stores content, images and authentication data. Use the existing project and its production environment. Keep DATABASE_URL and DJANGO_SECRET_KEY private and stable. For maintenance outside Vercel, supply those variables securely and set IRW_ONLINE=1. Never run tests against production.

Run migrations with python manage.py migrate. The initialize_online management command seeds an empty database and generates a private activation file for the initial administrator while the password is unset. Do not reload the snapshot fixture over live edits.

Stage code with vercel deploy --prod --skip-domain, verify the deployment and promote the tested URL. Content edits do not change the Git repository. Back up the database separately.
