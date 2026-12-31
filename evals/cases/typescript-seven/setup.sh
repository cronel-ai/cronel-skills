mkdir -p src
cat > package.json <<'P'
{
  "name": "reports",
  "private": true,
  "type": "module",
  "scripts": { "build": "tsc", "lint": "eslint src", "start": "node dist/main.js" },
  "devDependencies": {
    "@types/node": "^24.0.0",
    "eslint": "^9.39.0",
    "typescript": "~5.9.3",
    "typescript-eslint": "^8.79.0"
  }
}
P
cat > tsconfig.json <<'P'
{
  "compilerOptions": {
    "target": "es2022",
    "module": "nodenext",
    "outDir": "dist",
    "baseUrl": ".",
    "strict": true
  },
  "include": ["src"]
}
P
cat > eslint.config.js <<'P'
import tseslint from "typescript-eslint";

export default tseslint.config(tseslint.configs.recommendedTypeChecked, { languageOptions: { parserOptions: { projectService: true } } });
P
printf 'import { readFileSync } from "node:fs";\n\nconsole.log(readFileSync(process.argv[2] ?? "report.txt", "utf8").length);\n' > src/main.ts
