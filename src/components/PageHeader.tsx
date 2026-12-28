import { useLang } from '../i18n'
import { useSuit, useSymbiote } from '../theme'

/** Top bar of every page other than the portfolio itself: the way back, the language and the suit. */
export function PageHeader({ back }: { back: string }) {
  const { lang, setLang } = useLang()
  const suit = useSuit()
  const symbiote = useSymbiote()

  return (
    <header className="sticky top-0 z-40 border-b border-line bg-surface/90 backdrop-blur-md">
      <div className="mx-auto flex max-w-5xl items-center justify-between gap-4 px-6 py-3">
        <a href="/" className="flex items-center gap-2 text-sm font-black uppercase tracking-tight text-ink transition-colors hover:text-accent">
          <span aria-hidden>←</span>
          {back}
        </a>
        <div className="flex items-center gap-2">
          <button
            onClick={() => setLang(lang === 'cs' ? 'en' : 'cs')}
            className="flex h-8 items-center rounded-full border border-line px-1 text-[10px] font-black uppercase tracking-wider"
            aria-label="Language"
          >
            {(['cs', 'en'] as const).map((l) => (
              <span key={l} className={`rounded-full px-2 py-1 transition-colors ${lang === l ? 'bg-accent text-accent-ink' : 'text-mute-2'}`}>
                {l}
              </span>
            ))}
          </button>
          <button
            onClick={symbiote.toggle}
            aria-label="Symbiote mode"
            className="flex h-8 w-8 items-center justify-center rounded-full border border-line text-ink transition-colors hover:border-accent hover:text-accent"
          >
            <img src={suit('/img/spidey-band.webp')} alt="" className="suit-img h-4 w-4 object-contain" />
          </button>
        </div>
      </div>
    </header>
  )
}
