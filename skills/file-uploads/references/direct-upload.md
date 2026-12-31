# Direct upload to storage

The browser sends the file to the storage service. Your server only gives permission and checks the result.

1. The client asks your server, with name, size and type.
2. The server checks rights and quota, makes the key, saves a `pending` row and signs a permission for **this key, this type, this size, a few minutes**.
3. The client uploads.
4. The client says "done". Your server asks the storage for the real size and reads the first bytes. "Done" from the client is not proof, and it may never come: use a storage event or a clean-up job as well.
5. Check, set `ready`, or delete.

## On Amazon S3 and compatible services

**Size.** A signed `PUT` link has no field for a range of sizes. A signed `POST` form has one:

```python
form = s3.generate_presigned_post(
    Bucket="example-uploads", Key=key,
    Fields={"Content-Type": "application/pdf"},
    Conditions=[
        {"Content-Type": "application/pdf"},
        ["content-length-range", 1, 20 * 1024 * 1024],
    ],
    ExpiresIn=300,
)
```

Not every compatible service has the form; Cloudflare R2 does not. There, check the size after the upload, delete what is too large, and slow down accounts that repeat it. Test one byte over the limit against the real service, not a local copy.

**One link, many uses.** A signed link works until it expires, as often as someone likes, and an upload to an existing key replaces the object. So use a new key for each upload, and copy the checked file to a place the link cannot write to.

**Links that end early.** A link signed with temporary credentials stops when those credentials end, even if you asked for seven days.

**From the browser** the bucket needs a CORS rule for your origin. For uploads in parts, expose the `ETag` header, because the client has to send it back.

## Large and interrupted uploads

- From about 100 MB upload in parts. A part has 5 MiB to 5 GiB (the last may be smaller), with at most 10,000 parts. For a 200 GiB file, 5 MiB parts are too small: size divided by 10,000 is the lowest part size.
- Repeat a single failed part, not the whole file. Keep the upload id on the client, so that it can go on after a reload.
- Unfinished parts cost money and do not show up in a normal listing. Add a lifecycle rule that removes them after a few days. Look at the existing rules of the bucket first; setting rules replaces the old set.
- Without parts in the storage service, use the tus protocol. An IETF standard for resumable uploads is still a draft (draft 16, November 2026); use it only when both your client and your server support the same draft.

## What the person sees

- Show progress for each file, and allow cancel and retry. Cancel also has to stop the upload in the storage.
- Say the limit before they choose a file, in the same words as the error.
- On a phone the system may stop the app in the background. Use the platform's background transfer for anything that takes longer than a minute.

## Moving from "through the server" to direct

Keep the old way until the new one works for everybody. Company networks sometimes block the storage host. Log how many uploads start and how many finish; that number shows a problem before the support mail does.
