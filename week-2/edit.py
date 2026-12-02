import os, json, base64, shutil, urllib.request, urllib.error
KEY = os.environ["FAL_KEY"]  # from env, not stored
src = "kimchi-seedream45.jpg"
shutil.copy(src, "kimchi-seedream45-original.jpg")
uri = "data:image/jpeg;base64," + base64.b64encode(open(src, "rb").read()).decode()
prompt = ("Keep the image exactly as is. Add small Korean side dishes (banchan) in white ceramic dishes on the table "
          "beside the rice: seasoned spinach, braised black beans, and fish cake stir-fry. Match the existing lighting and style.")
req = urllib.request.Request("https://fal.run/fal-ai/bytedance/seedream/v4.5/edit", method="POST",
    data=json.dumps({"prompt": prompt, "image_urls": [uri], "image_size": "landscape_16_9", "num_images": 1}).encode(),
    headers={"Authorization": f"Key {KEY}", "Content-Type": "application/json"})
try:
    url = json.load(urllib.request.urlopen(req, timeout=240))["images"][0]["url"]
    urllib.request.urlretrieve(url, "kimchi-seedream45.jpg"); print("OK")
except urllib.error.HTTPError as e:
    print("FAIL", e.code, e.read()[:300])
