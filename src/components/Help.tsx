import { useRef } from 'react'
import { gsap, useGSAP } from '../gsap'
import { useLang } from '../i18n'
import { OPEN_CHAT } from './Chat'
import { SectionHeader } from './SectionHeader'

const proofCls =
  'inline-flex items-center gap-1.5 rounded-xl border border-line px-4 py-2.5 text-left text-xs font-bold uppercase tracking-wider text-ink transition-all duration-300 hover:-translate-y-0.5 hover:border-accent hover:text-accent'

/** What a visitor could want built, each with something on this site that already does it. */
export function Help() {
  const root = useRef<HTMLElement>(null)
  const header = useRef<HTMLDivElement>(null)
  const { t } = useLang()
  const h = t.help

  useGSAP(
    () => {
      gsap
        .timeline({ scrollTrigger: { trigger: root.current, start: 'top 80%', toggleActions: 'play none none reverse' } })
        .fromTo(header.current, { y: 20, opacity: 0 }, { y: 0, opacity: 1, duration: 0.6, ease: 'power3.out' })
        .fromTo('.help-item', { y: 30, opacity: 0 }, { y: 0, opacity: 1, duration: 0.5, stagger: 0.1, ease: 'back.out(1.4)' }, '-=0.3')
    },
    { scope: root },
  )

  return (
    <section ref={root} id="help" className="relative flex w-full flex-col items-center justify-center overflow-hidden border-t border-line-2 bg-surface px-6 py-16 text-ink md:px-16 lg:px-24">
      <SectionHeader ref={header} label={h.label} title={h.title} />

      <div className="z-10 grid w-full max-w-4xl grid-cols-1 gap-4 md:grid-cols-3 md:gap-6">
        {h.items.map((item, i) => (
          <div key={i} className="help-item flex flex-col rounded-2xl border border-line bg-surface-2/90 p-6 shadow-sm">
            <h3 className="mb-3 text-lg font-black uppercase leading-tight tracking-tight text-ink">{item.title}</h3>
            <p className="mb-6 text-sm font-medium leading-relaxed text-ink-3">{item.text}</p>
            <div className="mt-auto flex flex-col items-start gap-2">
              <span className="text-[10px] font-bold uppercase tracking-widest text-ink-3">{h.proof}</span>
              {item.proof.map((p) => (
                <a key={p.href} href={p.href} className={proofCls}>
                  {p.label}
                  <span aria-hidden>→</span>
                </a>
              ))}
              {item.chat && (
                <button type="button" onClick={() => window.dispatchEvent(new Event(OPEN_CHAT))} className={`${proofCls} cursor-pointer`}>
                  {item.chat}
                  <span aria-hidden>→</span>
                </button>
              )}
            </div>
          </div>
        ))}
      </div>

      <p className="z-10 mt-10 text-center text-sm font-medium text-ink-3 md:text-base">
        {h.note}{' '}
        <a href="#contact" className="font-bold text-accent underline underline-offset-4 transition-opacity hover:opacity-70">
          {h.cta}
        </a>
      </p>
    </section>
  )
}
