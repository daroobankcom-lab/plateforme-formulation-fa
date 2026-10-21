"use client";

/* Icône panier avec badge compteur — version 2 : classes globales,
   la logique (fetch /api/cart) est inchangée. */

import { useEffect, useState } from "react";
import Link from "next/link";
import Icon from "./Icon";

export default function CartIcon() {
  const [count, setCount] = useState(0);

  useEffect(() => {
    fetch("/api/cart")
      .then((r) => (r.ok ? r.json() : { count: 0 }))
      .then((d) => setCount(d.count || 0))
      .catch(() => setCount(0));
  }, []);

  return (
    <Link
      href="/cart"
      className="cart-icon"
      aria-label={`سبد خرید${count > 0 ? ` (${count} محصول)` : ""}`}
    >
      <Icon name="cart" size={20} />
      {count > 0 && <span className="cart-icon__badge">{count}</span>}
    </Link>
  );
}
