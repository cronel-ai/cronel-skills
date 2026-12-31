| Claim | Source | Version | Checked |
|---|---|---|---|
| Signed links: reusable until they expire, seven days at most, end with temporary credentials | https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html | current | 2026-12-31 |
| An upload to an existing key replaces the object | https://docs.aws.amazon.com/AmazonS3/latest/userguide/PresignedUrlUploadObject.html | current | 2026-12-31 |
| `content-length-range` in a POST policy | https://docs.aws.amazon.com/AmazonS3/latest/developerguide/HTTPPOSTForms.html | current | 2026-12-31 |
| `generate_presigned_post`: a value in `Fields` also has to be in `Conditions` | https://docs.aws.amazon.com/boto3/latest/reference/services/s3/client/generate_presigned_post.html | current | 2026-12-31 |
| Cloudflare R2 does not support the POST form | https://developers.cloudflare.com/r2/api/s3/presigned-urls/ | current | 2026-12-31 |
| Parts: 5 MiB to 5 GiB, 10,000 at most, advised from 100 MB | https://docs.aws.amazon.com/AmazonS3/latest/userguide/qfacts.html | current | 2026-12-31 |
| Unfinished parts are charged until stopped; lifecycle rule | https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html and https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpu-abort-incomplete-mpu-lifecycle-config.html | current | 2026-12-31 |
| New lifecycle rules replace the existing configuration | https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketLifecycleConfiguration.html | current | 2026-12-31 |
| Resumable uploads for HTTP is a draft | https://datatracker.ietf.org/doc/draft-ietf-httpbis-resumable-upload/ | draft 16 | 2026-12-31 |
| tus protocol | https://tus.io/protocols/resumable-upload | 1.0 | 2026-12-31 |
| Pillow warns above 89,478,485 pixels and raises above twice that | https://pillow.readthedocs.io/en/stable/reference/Image.html | stable | 2026-12-31 |
| sharp: `limitInputPixels` is 268,402,689; metadata is removed by default with the orientation; `autoOrient` | https://sharp.pixelplumbing.com/api-constructor/, https://sharp.pixelplumbing.com/api-output/, https://sharp.pixelplumbing.com/api-operation/ | current | 2026-12-31 |
| `tarfile`: `data` filter by default since 3.14, no filter blocks everything | https://docs.python.org/3/library/tarfile.html | 3.14 | 2026-12-31 |
| `zipfile` removes `..` and does not limit resources | https://docs.python.org/3/library/zipfile.html | 3.14 | 2026-12-31 |
| `filepath.IsLocal` looks at the path text only; `os.OpenRoot` | https://pkg.go.dev/path/filepath and https://pkg.go.dev/os | Go 1.20, 1.24 | 2026-12-31 |
| `nosniff` | https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Content-Type-Options | current | 2026-12-31 |
