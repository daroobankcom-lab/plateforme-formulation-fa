/**
 * Les pages de paiement (succès / échec) sont transactionnelles et propres à
 * une commande : elles ne doivent pas être indexées.
 * Les métadonnées ne peuvent pas être exportées depuis un composant client,
 * d'où ce layout serveur commun à /checkout/*.
 */
export const metadata = {
  robots: { index: false, follow: false },
};

export default function CheckoutLayout({ children }: { children: React.ReactNode }) {
  return children;
}
