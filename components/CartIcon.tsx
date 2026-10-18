"use client";

/* Icône panier avec badge compteur */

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
      style={{
        position: "relative",
        display: "inline-flex",
        alignItems: "center",
        justifyContent: "center",
        width: 44,
        height: 44,
        borderRadius: 8,
        background: "var(--paper)",
        border: "1px solid var(--line)",
        color: "var(--pine-d)",
        transition: "all 0.18s ease",
      }}
    >
      <Icon name="cart" size={20} />
      {count > 0 && (
        <span
          style={{
            position: "absolute",
            top: -6,
            insetInlineEnd: -6,
            minWidth: 20,
            height: 20,
            borderRadius: 10,
            background: "var(--brass-d)",
            color: "var(--white)",
            fontSize: "0.72rem",
            fontWeight: 800,
            display: "grid",
            placeItems: "center",
            padding: "0 5px",
          }}
        >
          {count}
        </span>
      )}
    </Link>
  );
}
