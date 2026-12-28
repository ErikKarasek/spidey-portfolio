import { PageHeader } from '../components/PageHeader'
import { profile } from '../content'
import { useLang } from '../i18n'
import { privacy } from './content'

const text = 'max-w-2xl text-sm font-medium leading-relaxed text-ink-3 md:text-base'

export function Privacy() {
  const { lang } = useLang()
  const p = privacy[lang]

  return (
    <div className="min-h-screen bg-surface text-ink">
      <PageHeader back={p.back} />
      <main className="mx-auto max-w-5xl px-6 pb-24">
        <section className="border-b border-line py-14 md:py-20">
          <span className="text-[10px] font-bold uppercase tracking-[0.2em] text-accent md:text-xs">{p.label}</span>
          <h1 className="mt-2 text-[clamp(1.75rem,10vw,2.25rem)] font-black italic uppercase tracking-tighter text-ink [text-shadow:3px_3px_0_var(--color-accent-soft)] md:text-6xl">{p.title}</h1>
          <p className={`mt-5 ${text}`}>{p.lead}</p>
          <p className="mt-4 text-xs font-semibold text-mute">{p.updated}</p>
        </section>

        {p.sections.map((s) => (
          <section key={s.heading} className="border-b border-line py-12 md:py-16">
            <h2 className="mb-6 text-2xl font-black italic uppercase tracking-tighter text-ink md:text-4xl">{s.heading}</h2>
            <div className="flex flex-col gap-8">
              {s.items?.map((i) => (
                <div key={i.title}>
                  <h3 className="text-base font-black uppercase tracking-tight text-ink">{i.title}</h3>
                  <p className={`mt-2 ${text}`}>{i.text}</p>
                  {i.link && (
                    <a href={i.link.href} target="_blank" rel="noreferrer" className="mt-2 inline-block text-sm font-bold text-accent underline underline-offset-4">
                      {i.link.label} <span aria-hidden>↗</span>
                    </a>
                  )}
                </div>
              ))}
              {s.body?.map((b) => (
                <p key={b} className={text}>{b}</p>
              ))}
            </div>
          </section>
        ))}

        <section className="py-12 md:py-16">
          <h2 className="mb-4 text-2xl font-black italic uppercase tracking-tighter text-ink md:text-4xl">{p.contact.heading}</h2>
          <p className={text}>
            {p.contact.text}{' '}
            <a href={`mailto:${profile.email}`} className="font-bold text-accent underline underline-offset-4">{profile.email}</a>
          </p>
        </section>
      </main>
    </div>
  )
}
