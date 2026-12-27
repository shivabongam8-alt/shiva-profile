# Bongam Shiva kumar — Portfolio

A static portfolio hosted on GitHub Pages. Artwork is sourced dynamically from the Google Drive folder below.

## Google Drive automatic sync

Source folder: https://drive.google.com/drive/folders/1JrNBArlKV16iwLmcg5iWP8WjWP9Jr_Fi

The sync script discovers every immediate subfolder (Adv Works, Illustrations, Manual Works, and future folders) and indexes image files inside them. GitHub Actions runs every 15 minutes and can also be triggered manually.

### One-time Google setup (required)

1. In Google Cloud Console, create/select a project and enable **Google Drive API**.
2. Create a service account and download its JSON key.
3. Share the Portfolio folder with the service account email as **Viewer**.
4. Make the Portfolio folder's artwork publicly viewable: in Drive, share the Portfolio folder → General access → **Anyone with the link** → Viewer. This is necessary because GitHub Pages is public. Do not make unrelated Drive folders public.
5. In this GitHub repository open **Settings → Secrets and variables → Actions → New repository secret**. Name it `DRIVE_SERVICE_ACCOUNT_JSON` and paste the entire service-account JSON key as its value.
6. Open **Settings → Pages** and set **Deploy from a branch**, branch `main`, folder `/(root)`.
7. Open **Actions**, enable workflows if prompted, then run **Sync Google Drive portfolio** once.

### Add work

Create a new folder directly inside Portfolio or upload images into an existing subfolder. The folder name becomes the gallery category. Supported formats: JPG, JPEG, PNG, GIF, WEBP. Changes appear after the next successful scheduled sync.

### Important

- This repository is public. Do not commit service-account keys or private artwork.
- The website only indexes image files in immediate child folders; it does not recursively index nested subfolders.
- Scheduled GitHub Actions runs may be delayed. Use the manual workflow run for an immediate refresh.
- The website is live only after Pages is enabled and the first deployment completes.
