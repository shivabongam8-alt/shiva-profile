import json, os, mimetypes, datetime
from google.oauth2 import service_account
from googleapiclient.discovery import build

FOLDER_ID = "1JrNBArlKV16iwLmcg5iWP8WjWP9Jr_Fi"
SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]
creds_json = os.environ["DRIVE_SERVICE_ACCOUNT_JSON"]
creds = service_account.Credentials.from_service_account_info(json.loads(creds_json), scopes=SCOPES)
drive = build("drive", "v3", credentials=creds, cache_discovery=False)
def children(parent):
    out, token = [], None
    while True:
        res = drive.files().list(q=f"'{parent}' in parents and trashed=false", pageSize=1000, pageToken=token, fields="nextPageToken,files(id,name,mimeType,webViewLink,thumbnailLink)").execute()
        out.extend(res.get("files", [])); token = res.get("nextPageToken")
        if not token: return out
def image_url(fid): return f"https://drive.google.com/thumbnail?id={fid}&sz=w1600"
items=[]
for folder in children(FOLDER_ID):
    if folder["mimeType"] != "application/vnd.google-apps.folder": continue
    for f in children(folder["id"]):
        if not f["mimeType"].startswith("image/"): continue
        items.append({"id":f["id"],"name":os.path.splitext(f["name"])[0],"category":folder["name"],"thumbnail":image_url(f["id"]),"image":image_url(f["id"]),"drive_url":f"https://drive.google.com/file/d/{f['id']}/view"})
items.sort(key=lambda x:(x["category"].lower(),x["name"].lower()))
with open("gallery.json","w",encoding="utf-8") as out:
    json.dump({"generated_at":datetime.datetime.now(datetime.timezone.utc).isoformat(),"items":items},out,ensure_ascii=False,indent=2)
print(f"Indexed {len(items)} images across {len(set(x['category'] for x in items))} folders.")
