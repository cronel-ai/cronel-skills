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
| nginx: 1 MB, own 413 answer | https://nginx.org/en/docs/http/ngx_http_core_module.html#client_max_body_size | current | 2026-12-31 |
| Vercel Functions: 4.5 MB, larger bodies in beta | https://vercel.com/docs/functions/limitations | current | 2026-12-31 |
| Express: 100 kB for JSON; NestJS takes the same default | https://expressjs.com/en/5x/api/express/ , https://docs.nestjs.com/faq/raw-body | 5, 12 | 2026-12-31 |
| multer: no limit on size and number by default | https://github.com/expressjs/multer | current | 2026-12-31 |
| Fastify: `bodyLimit` 1 MiB; multipart limits each file, not the sum | https://fastify.dev/docs/latest/Reference/Server/ , https://github.com/fastify/fastify-multipart | 5.12 | 2026-12-31 |
| Hono: `bodyLimit` | https://hono.dev/docs/middleware/builtin/body-limit | 5 | 2026-12-31 |
| Next.js server actions: 1 MB | https://nextjs.org/docs/app/api-reference/config/next-config-js/serverActions | current | 2026-12-31 |
| FastAPI: `max_body_size`, form limits, 413 and 400 | https://fastapi.tiangolo.com/advanced/request-body-limits/ | 0.164 | 2026-12-31 |
| Django: the two settings, files left out, ASGI | https://docs.djangoproject.com/en/6.1/ref/settings/ | 6.1 | 2026-12-31 |
| PHP: 2 MB, 8 MB, empty `$_POST` and `$_FILES` | https://www.php.net/manual/en/ini.core.php | 8.6 | 2026-12-31 |
| Laravel: `mimes`, `extensions` | https://laravel.com/docs/13.x/validation | 13 | 2026-12-31 |
| Rack limits a form with files to 10 GiB | https://github.com/rack/rack/blob/v3.2.9/lib/rack/multipart/parser.rb | 3.2.9 | 2026-12-31 |
| Laravel answers 413 above `post_max_size` | https://github.com/laravel/framework/blob/13.x/src/Illuminate/Http/Middleware/ValidatePostSize.php | 13 | 2026-12-31 |
| Active Storage finds the type from the data | https://guides.rubyonrails.org/active_storage_overview.html | 8.1 | 2026-12-31 |
| Spring Boot: 1 MB and 10 MB | https://docs.spring.io/spring-boot/appendix/application-properties/index.html | current | 2026-12-31 |
| ASP.NET Core: 30,000,000 bytes and 128 MB, IIS | https://learn.microsoft.com/en-us/aspnet/core/mvc/models/file-uploads | current | 2026-12-31 |
| Go: `MaxBytesReader`; `maxMemory` divides memory from disk | https://pkg.go.dev/net/http | current | 2026-12-31 |

The part about the message is our own judgement.
