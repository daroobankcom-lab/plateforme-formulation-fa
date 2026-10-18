/**
 * Le panier est une page privée : on empêche son indexation.
 * Les métadonnées ne peuvent pas être exportées depuis un composant client
 * (la page est en « use client »), d'où ce layout serveur — même motif que
 * pour /login et /register.
 */
export const metadata = {
  title: "سبد خرید — کاسمتیک‌پرو",
  robots: { index: false, follow: false },
};

export default function CartLayout({ children }: { children: React.ReactNode }) {
  return children;
}
