import Link from "next/link";
import { lireComptes } from "@/lib/users";
import { lireAchats } from "@/lib/purchase";
import { num, dateCourtFa } from "@/lib/store";
import { exigerAdminPage } from "@/lib/admin-page";

export const dynamic = "force-dynamic";

export default async function AdminUsersPage() {
  await exigerAdminPage();
  const comptes = await lireComptes();
  const achats = await lireAchats();

  // Compter les achats par utilisateur
  const achatsParUser = achats.reduce((acc, achat) => {
    acc[achat.email] = (acc[achat.email] || 0) + 1;
    return acc;
  }, {} as Record<string, number>);

  return (
    <>
      <div className="adm-head">
        <div>
          <h2>Utilisateurs</h2>
          <p className="muted" style={{ margin: 0, fontSize: "0.9rem" }}>
            {num(comptes.length)} compte{comptes.length > 1 ? "s" : ""} enregistré{comptes.length > 1 ? "s" : ""}
          </p>
        </div>
        <Link href="/admin" className="btn btn--ghost btn--sm">
          ← Retour au tableau de bord
        </Link>
      </div>

      <div className="adm-panel" style={{ marginBlockEnd: 0 }}>
        {comptes.length === 0 ? (
          <p className="muted" style={{ margin: 0, fontSize: "0.9rem" }}>
            Aucun utilisateur enregistré. Les utilisateurs apparaîtront ici après leur inscription.
          </p>
        ) : (
          <div className="table-scroll">
            <table className="table">
              <thead>
                <tr>
                  <th>Nom</th>
                  <th>Email</th>
                  <th>موبایل</th>
                  <th>Rôle</th>
                  <th>Inscription</th>
                  <th>Achats</th>
                </tr>
              </thead>
              <tbody>
                {comptes.map((compte) => (
                  <tr key={compte.id}>
                    <td>
                      <strong>{compte.name || "—"}</strong>
                    </td>
                    <td style={{ fontFamily: "monospace", fontSize: "0.85rem" }}>{compte.email}</td>
                    <td dir="ltr" style={{ fontFamily: "monospace", fontSize: "0.85rem" }}>
                      {compte.telephone || "—"}
                    </td>
                    <td>
                      <span className={compte.role === "admin" ? "pill pill--admin" : "pill"}>
                        {compte.role === "admin" ? "Administrateur" : "Étudiant"}
                      </span>
                    </td>
                    <td style={{ fontSize: "0.85rem" }}>{dateCourtFa(compte.createdAt)}</td>
                    <td>
                      <strong>{num(achatsParUser[compte.email] || 0)}</strong>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>


    </>
  );
}
