// scripts/ts-resolver.mjs — رزرولور ESM برای اجرای مستقیم ماژول‌های TypeScript
// در تست‌های `.mjs` (بدون بیلد).
//
// چرا لازم است : Node با `--experimental-strip-types` بتواند `.ts` را اجرا کند،
// اما resolver پیش‌فرض ESM نام ماژول‌های نسبی را بدون پسوند نمی‌پذیرد، و پروژه
// هم مثل بقیهٔ پروژه‌های Next/TS از importهای بدون پسوند استفاده می‌کند. این
// resolver همان import را با `.ts`/`.tsx`/`<name>/index.ts` امتحان می‌کند و در
// غیر این صورت به resolver پیش‌فرض می‌سپارد.
//
// اجرا (تست عناوین مسیر خرید) :
//   node --experimental-strip-types --experimental-loader ./scripts/ts-resolver.mjs \
//        scripts/tests-titres-achat.mjs
export async function resolve(specifier, context, next) {
  if (specifier.startsWith("./") || specifier.startsWith("../") || specifier.startsWith("/")) {
    for (const candidate of [specifier + ".ts", specifier + ".tsx", specifier + "/index.ts"]) {
      try {
        return await next(candidate, context);
      } catch {
        // پسوند بعدی را امتحان کن.
      }
    }
  }
  return next(specifier, context);
}
