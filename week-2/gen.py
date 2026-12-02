import os, json, urllib.request, urllib.error
KEY = os.environ["FAL_KEY"]  # key is read from env, never stored in this file
PROMPT = ("Appetizing YouTube thumbnail photo of Korean kimchi-jjigae, bubbling red stew in a black earthenware "
          "ttukbaegi with tofu, pork and kimchi, steam rising, bowl of rice beside, dark wooden table, "
          "warm dramatic lighting, shallow depth of field, vibrant, ultra realistic food photography, no text")
MODELS = {
  "seedream45": ("fal-ai/bytedance/seedream/v4.5/text-to-image", {"image_size": "landscape_16_9"}),
  "flux2turbo": ("fal-ai/flux-2/turbo", {"image_size": "landscape_16_9"}),
  "flux1dev":   ("fal-ai/flux/dev", {"image_size": "landscape_16_9"}),
}
for name, (mid, extra) in MODELS.items():
    req = urllib.request.Request(f"https://fal.run/{mid}", method="POST",
        data=json.dumps({"prompt": PROMPT, "num_images": 1, **extra}).encode(),
        headers={"Authorization": f"Key {KEY}", "Content-Type": "application/json"})
    try:
        url = json.load(urllib.request.urlopen(req, timeout=180))["images"][0]["url"]
        urllib.request.urlretrieve(url, f"kimchi-{name}.jpg")
        print(name, "OK")
    except urllib.error.HTTPError as e:
        print(name, "FAIL", e.code, e.read()[:200])
    except Exception as e:
        print(name, "FAIL", e)
