import { useLang } from '../i18n'

/** The site has no footer, so this line stands in for one at the end of each page. */
export function PrivacyLink({ className = '' }: { className?: string }) {
  const { t } = useLang()
  return (
    <p className={`text-xs font-semibold text-mute ${className}`}>
      <a href="/privacy/" className="underline underline-offset-4 transition-colors hover:text-accent">
        {t.privacy.link}
      </a>
    </p>
  )
}
