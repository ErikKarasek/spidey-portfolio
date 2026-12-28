import type { Lang } from '../content'

type Item = { title: string; text: string; link?: { label: string; href: string } }
type Page = {
  meta: { title: string; description: string }
  back: string
  label: string
  title: string
  lead: string
  updated: string
  sections: { heading: string; body?: string[]; items?: Item[] }[]
  contact: { heading: string; text: string }
}

// Describes what the code really does. When a form, an embed, an API or a mail provider changes,
// this text and the date in `updated` change with it.
export const privacy: Record<Lang, Page> = {
  cs: {
    meta: {
      title: 'Ochrana soukromí | Erik Karásek',
      description: 'Co se na erikkarasek.cz děje s tvými údaji: kontaktní formulář, AI chat, měření návštěvnosti a obsah z jiných služeb.',
    },
    back: 'Portfolio',
    label: 'Bez právničiny',
    title: 'Ochrana soukromí',
    lead: 'Tenhle web dělám a provozuju sám, takže za údaje, které mi přes něj pošleš, odpovídám já, Erik Karásek. Neprodávám je, nejsou tu reklamy a nikoho nesleduju napříč weby.',
    updated: 'Naposledy upraveno 28. prosince 2026',
    sections: [
      {
        heading: 'Co mi můžeš poslat',
        items: [
          {
            title: 'Kontaktní formulář',
            text: 'Jméno, e-mail a zprávu použiju jen k tomu, abych ti odpověděl. Web je nikam neukládá, pošle mi je e-mailem přes službu Resend. Ta je zpracovává v USA a uchovává 30 dní. Zpráva pak zůstane v mojí schránce, dokud ji potřebuju k domluvě. Když napíšeš, smažu ji dřív.',
            link: { label: 'Jak s daty zachází Resend', href: 'https://resend.com/security/gdpr' },
          },
          {
            title: 'AI chat',
            text: 'V chatu odpovídá umělá inteligence, ne já. Tvoje otázka a pár předchozích zpráv jdou ke Cloudflare, kde model běží. Já konverzace neukládám a nečtu. Cloudflare uvádí, že je po odpovědi neuchovává a netrénuje na nich modely. Aby chat nikdo nezahltil, server si chvíli drží v paměti IP adresu. Osobní údaje do něj radši nepiš, k odpovědi nejsou potřeba.',
            link: { label: 'Jak s daty zachází Workers AI', href: 'https://developers.cloudflare.com/workers-ai/platform/data-usage/' },
          },
        ],
      },
      {
        heading: 'Co běží na pozadí',
        items: [
          {
            title: 'Hosting a návštěvnost',
            text: 'Web běží na Cloudflare, které při načtení stránky zpracuje technické údaje jako IP adresu a typ prohlížeče. Návštěvnost měří Cloudflare Web Analytics. Ukazuje mi souhrnná čísla, ne konkrétní lidi, a podle Cloudflare k tomu nepoužívá cookies.',
            link: { label: 'Zásady Cloudflare', href: 'https://www.cloudflare.com/privacypolicy/' },
          },
          {
            title: 'Ochrana proti spamu',
            text: 'U formuláře je Cloudflare Turnstile. Podle údajů o prohlížeči a připojení pozná, jestli zprávu posílá člověk. Bez něj by mi chodil hlavně spam.',
            link: { label: 'Zásady Turnstile', href: 'https://www.cloudflare.com/turnstile-privacy-policy/' },
          },
          {
            title: 'Obsah z jiných služeb',
            text: 'Náhledy videí se načítají z YouTube a informace o verzích ke stažení z GitHubu. Když zrovna streamuju, načte se i přehrávač Kicku nebo Twitche. Tyhle služby při tom uvidí tvoji IP adresu a přehrávače si můžou uložit vlastní cookies.',
          },
          {
            title: 'Uložené v tvém prohlížeči',
            text: 'Web si pamatuje jazyk, vzhled a jestli máš vypnutý zvuk. Zůstává to jen u tebe a vymažeš to spolu s daty webu v nastavení prohlížeče.',
          },
        ],
      },
      {
        heading: 'Na co máš právo',
        body: [
          'Údaje zpracovávám na základě oprávněného zájmu: abych mohl odpovědět na zprávu, provozovat chat a udržet web bezpečný a funkční.',
          'Můžeš chtít vědět, jaké údaje o tobě mám, nechat je opravit nebo smazat, omezit jejich zpracování nebo proti němu vznést námitku. Stačí mi napsat.',
          'Když ti přijde, že s údaji nezacházím správně, můžeš si stěžovat u Úřadu pro ochranu osobních údajů na uoou.gov.cz.',
        ],
      },
    ],
    contact: { heading: 'Máš dotaz?', text: 'Napiš mi na' },
  },
  en: {
    meta: {
      title: 'Privacy | Erik Karásek',
      description: 'What happens to your data on erikkarasek.cz: the contact form, the AI chat, visitor statistics and content from other services.',
    },
    back: 'Portfolio',
    label: 'In plain words',
    title: 'Privacy',
    lead: 'I build and run this site myself, so I, Erik Karásek, am responsible for the data you send me through it. I do not sell it, there are no ads, and nobody is tracked across other sites.',
    updated: 'Last updated 28 December 2026',
    sections: [
      {
        heading: 'What you can send me',
        items: [
          {
            title: 'Contact form',
            text: 'I use your name, e-mail and message only to reply to you. The site does not store them, it e-mails them to me through a service called Resend, which processes them in the United States and keeps them for 30 days. The message then stays in my mailbox for as long as I need it to deal with what you wrote about. Ask me and I will delete it sooner.',
            link: { label: 'How Resend handles data', href: 'https://resend.com/security/gdpr' },
          },
          {
            title: 'AI chat',
            text: 'The chat is answered by artificial intelligence, not by me. Your question and a few earlier messages go to Cloudflare, where the model runs. I do not store or read the conversations. Cloudflare states that it does not keep them after answering and does not train models on them. To stop anyone from flooding the chat, the server briefly holds the IP address in memory. Please leave personal details out, they are not needed for an answer.',
            link: { label: 'How Workers AI handles data', href: 'https://developers.cloudflare.com/workers-ai/platform/data-usage/' },
          },
        ],
      },
      {
        heading: 'What runs in the background',
        items: [
          {
            title: 'Hosting and visitor numbers',
            text: 'The site runs on Cloudflare, which processes technical data such as your IP address and browser type when a page loads. Visits are counted by Cloudflare Web Analytics. It shows me totals, not individual people, and Cloudflare states that it does so without cookies.',
            link: { label: 'Cloudflare privacy policy', href: 'https://www.cloudflare.com/privacypolicy/' },
          },
          {
            title: 'Spam protection',
            text: 'The form uses Cloudflare Turnstile, which looks at browser and connection data to tell whether a person is sending the message. Without it I would mostly get spam.',
            link: { label: 'Turnstile privacy policy', href: 'https://www.cloudflare.com/turnstile-privacy-policy/' },
          },
          {
            title: 'Content from other services',
            text: 'Video thumbnails load from YouTube and details of downloadable versions from GitHub. While I am streaming, the Kick or Twitch player loads too. Those services see your IP address when that happens, and the players may set cookies of their own.',
          },
          {
            title: 'Saved in your browser',
            text: 'The site remembers your language, the look you picked and whether sound is off. That stays with you, and clearing the site data in your browser removes it.',
          },
        ],
      },
      {
        heading: 'Your rights',
        body: [
          'I process the data on the basis of legitimate interest: to answer your message, run the chat and keep the site safe and working.',
          'You can ask what data I have about you, have it corrected or deleted, restrict its processing or object to it. Just write to me.',
          'If you think I am not handling your data properly, you can complain to the Czech Office for Personal Data Protection at uoou.gov.cz.',
        ],
      },
    ],
    contact: { heading: 'Any questions?', text: 'Write to me at' },
  },
}
