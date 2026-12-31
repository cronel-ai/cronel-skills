mkdir -p app/products lib
echo '{"name":"shop","private":true,"scripts":{"dev":"next dev","build":"next build"},"dependencies":{"next":"16.5.2","react":"19.3.0","react-dom":"19.3.0","zod":"4.6.0"}}' > package.json
cat > next.config.ts <<'P'
import type { NextConfig } from "next";

const config: NextConfig = { cacheComponents: true };
export default config;
P
cat > lib/products.ts <<'P'
import { cacheLife, cacheTag } from "next/cache";
import { db } from "./db";

export async function listProducts() {
  "use cache";
  cacheLife("hours");
  cacheTag("products");
  return db.products.all();
}
P
cat > app/products/actions.ts <<'P'
"use server";

import { revalidateTag } from "next/cache";
import { z } from "zod";
import { requireEditor } from "@/lib/auth";
import { db } from "@/lib/db";

const Input = z.object({ id: z.string(), price: z.coerce.number().int().positive() });

export async function savePrice(form: FormData) {
  await requireEditor();
  const { id, price } = Input.parse(Object.fromEntries(form));
  await db.products.setPrice(id, price);
  revalidateTag("products", "max");
}
P
cat > app/products/page.tsx <<'P'
import { Suspense } from "react";
import { listProducts } from "@/lib/products";
import { savePrice } from "./actions";

export default async function Page() {
  const products = await listProducts();
  return (
    <ul>
      {products.map((p) => (
        <li key={p.id}>
          {p.name}: {p.price}
          <form action={savePrice}>
            <input type="hidden" name="id" value={p.id} />
            <input name="price" defaultValue={p.price} aria-label={`Price of ${p.name}`} />
            <button>Save</button>
          </form>
        </li>
      ))}
    </ul>
  );
}
P
printf 'export async function requireEditor() {}\n' > lib/auth.ts
printf 'export const db: any = {};\n' > lib/db.ts
