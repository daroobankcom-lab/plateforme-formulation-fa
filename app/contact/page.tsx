import { envoyerMessage } from "./actions";
import Icon from "@/components/Icon";

export const metadata = {
  title: "تماس با ما — کاسمتیک‌پرو",
  description: "سؤال، مشاوره یا پیشنهاد خود را با ما در میان بگذارید.",
};

export default function ContactPage() {
  return (
    <main>
      <section className="section section--tight">
        <div className="container" style={{ maxWidth: 720 }}>
          <p className="eyebrow">تماس با ما</p>
          <h1 style={{ fontSize: "2.25rem" }}>گفت‌وگو کنیم</h1>
          <p className="lede">
            برای مشاوره آموزشی، ثبت‌نام گروهی یا هر پرسشی، پیام خود را بفرستید؛
            در اولین فرصت پاسخ می‌دهیم.
          </p>

          <form
            action={async (fd: FormData) => {
              "use server";
              await envoyerMessage(fd);
            }}
            style={{
              marginTop: 28,
              background: "var(--white)",
              border: "1px solid var(--line)",
              borderRadius: 16,
              padding: "30px 32px",
            }}
          >
            <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 16 }}>
              <label className="field">
                <span>نام و نام خانوادگی *</span>
                <input type="text" name="name" required placeholder="مثال: سارا محمدی" />
              </label>
              <label className="field">
                <span>ایمیل *</span>
                <input type="email" name="email" required placeholder="you@example.com" dir="ltr" />
              </label>
            </div>
            <label className="field">
              <span>موضوع</span>
              <input type="text" name="sujet" placeholder="مثلاً: مشاوره انتخاب دوره" />
            </label>
            <label className="field">
              <span>پیام شما *</span>
              <textarea name="texte" required placeholder="پیام خود را بنویسید…" style={{ minHeight: 150 }} />
            </label>
            <button className="btn btn--primary" type="submit">
              ارسال پیام
            </button>
            <p className="meta" style={{ marginTop: 12 }}>
              اطلاعات شما محرمانه می‌ماند و فقط برای پاسخ‌گویی استفاده می‌شود.
            </p>
          </form>

          <div className="grid grid--3" style={{ marginTop: 36 }}>
            {[
              { t: "ایمیل", d: "info@cosmetique-pro.example", i: "message-circle" as const },
              { t: "ساعات پاسخ‌گویی", d: "شنبه تا پنجشنبه، ۹ تا ۱۷", i: "file-text" as const },
              { t: "پشتیبانی آموزشی", d: "پاسخ در کمتر از ۲۴ ساعت", i: "zap" as const },
            ].map((x) => (
              <div key={x.t} className="card" style={{ padding: 22 }}>
                <div style={{ marginBottom: 8, color: "var(--pine)", display: "flex" }}><Icon name={x.i} size={24} /></div>
                <strong style={{ display: "block", marginBottom: 4 }}>{x.t}</strong>
                <span className="meta">{x.d}</span>
              </div>
            ))}
          </div>
        </div>
      </section>
    </main>
  );
}
