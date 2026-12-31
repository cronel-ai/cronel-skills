# Images, archives and documents

A small file can become huge when it is opened. Set limits before you decode, and do the work in a job with a time and memory limit, not in the web request.

## Images

- Read width and height from the header first and refuse what is too large. A file of a few kilobytes can ask for gigabytes of memory.
- **Pillow** only warns above about 89 million pixels, and raises an error above twice that. Turn the warning into an error and set your own limit:

```python
import warnings
from PIL import Image, ImageOps

Image.MAX_IMAGE_PIXELS = 40_000_000
warnings.simplefilter("error", Image.DecompressionBombWarning)

with Image.open(path, formats=["JPEG", "PNG", "WEBP"]) as im:
    im = ImageOps.exif_transpose(im).convert("RGB")
    im.thumbnail((2000, 2000))
    im.save(out, "WEBP", quality=82)
```

- **sharp** stops at about 268 million pixels by default (`limitInputPixels`). Lower it. It removes metadata by default, and the rotation with it, so call `.autoOrient()` first or photos lie on their side.
- Count the frames of animated images. Ten thousand small frames are also a large image.
- Name the formats you accept. Otherwise the library tries every decoder it has.

## Archives

- Before unpacking, limit the number of entries, the size of each and the total. Do not believe the sizes written in the archive: count while you write, and stop.
- Do not unpack archives inside archives.
- A name such as `../../etc/cron.d/x`, an absolute path or a link can write outside the folder. Refuse links. Check the final path:

```go
if !filepath.IsLocal(filepath.FromSlash(name)) { // Go 1.20 and later
    return fmt.Errorf("entry outside the folder: %q", name)
}
```

  This looks at the text of the path only. A link that is already in the folder needs a second guard, such as `os.OpenRoot` (Go 1.24).

- **Python `tarfile`** uses the safer `data` filter by default only since 3.14. Before that, pass `filter="data"` yourself. The documentation says that no filter stops everything, so keep your own limits.
- **Python `zipfile`** removes `..` when it extracts, but sets no limit on size.
- Unpack into a new empty folder and delete it afterwards, also after an error.

## Spreadsheets and CSV

- A cell that starts with `=`, `+`, `-` or `@` can run as a formula when someone opens your export. Decide with the person how to write such cells; a leading apostrophe is common, and it changes the data for programs that read the file.
- On import, report the line number and the reason for every refused row, and let the person choose between all or nothing and the good rows only.

## PDF and office files

- Converters are large programs that read hostile input. Run them in a container without network, without secrets, with a time limit, and keep them up to date.
- A document can load things from the network while it is converted. No network means that it cannot.
- Do not show the text of a document to a language model that has tools before you have read the `prompt-injection` skill.

## Test files to keep

An image with 50,000 x 50,000 pixels, a photo with a location, a rotated phone photo, an animated image, an archive with `../x`, one with a link, one that unpacks to several gigabytes, an empty file, and a real file from each program your customers use. Make the hostile ones with a script in the tests; do not download them.
