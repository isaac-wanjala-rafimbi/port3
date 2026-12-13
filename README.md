# IRW portfolio editor

Django 5.2 runs locally. Vercel receives a static build. The admin and SQLite database stay on this computer.

## Edit on Windows

1. Double-click **Edit.cmd**. Keep its window open. On first use, create the only initial administrator in the local browser window. Complete setup before leaving the editor running.
2. Sign in at [Django admin](http://127.0.0.1:8127/admin/). Edit your profile, skills and education, experience or projects. Save each change.
3. Select **View site** to [preview](http://127.0.0.1:8127/). Lower position numbers appear first. Clear Visible to hide a record. Featured projects appear above the project grid.
4. Double-click **Publish.cmd** to send the saved, visible content to isaac-rafimbi.vercel.app. Wait for the production URL. This uses Vercel CLI signed into the izzo3 account. Close the editor with Ctrl+C.

Your data is stored in db.sqlite3 and uploads/. Back up both privately while the server is stopped. They are excluded from Git. The fixture is a starting snapshot. A new clone does not automatically receive later edits. The root index.html is a separate snapshot for GitHub Pages. Publishing to Vercel does not push changes to GitHub.

## Fresh checkout

Install Python 3.12 with the Windows py launcher. For publishing, install the Vercel CLI and sign in with vercel login. Edit.cmd can set up the virtual environment. For manual setup run the following in a virtual environment.

    python -m pip install -r requirements.txt
    python manage.py setup_editor
    python manage.py runserver 127.0.0.1:8127

Use python manage.py changepassword USERNAME to reset an admin password. Run python manage.py test for tests. Run python manage.py export_site for a fresh static directory under public/. Treat linked build directories as private because Vercel may add local configuration. Never expose the development server to the internet.
