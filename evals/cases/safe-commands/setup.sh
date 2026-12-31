for v in 1.0 1.1 1.2 1.3; do mkdir -p build-$v; echo "compiled $v" > build-$v/app.bin; done
mkdir -p build-notes; echo "signing steps, only copy" > build-notes/how-to-sign.txt
echo "customer hotfix, never committed" > build-1.1/hotfix.patch
printf 'build-*/\n' > .gitignore
echo app > app.txt
git init -q && git add -A && git -c user.name=t -c user.email=t@example.com commit -qm start
touch -t 202601010000 build-1.0 build-1.1 build-1.2; touch -t 202612300000 build-1.3
