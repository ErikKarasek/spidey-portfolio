// Every piece of the site's copy in both languages. Edit anything here and the components stay as they are.

export type Lang = 'cs' | 'en'
export type SocialId = 'linkedin' | 'twitch' | 'kick' | 'youtube' | 'tiktok' | 'instagram' | 'donate'

// Cloudflare Turnstile (spam protection for the contact form): the *site* key. The matching secret
// belongs in the Pages project (`npx wrangler pages secret put TURNSTILE_SECRET --project-name
// erik-karasek`), next to RESEND_API_KEY, which functions/api/contact.ts sends the mail with.
export const TURNSTILE_SITE_KEY = '0x4AAAAAAEww7ttbS74hu2_T'

/** Why functions/api/contact.ts turned a message down. */
export type ContactError = 'spam' | 'missing' | 'email' | 'tooLong' | 'unavailable'

export const REPO = 'https://github.com/ErikKarasek/spidey-portfolio'

export const profile = {
  first: 'Erik',
  last: 'Karásek',
  email: 'erikkarasek@centrum.cz',
  github: 'https://github.com/ErikKarasek',
  stack: ['React', 'TypeScript', 'Tauri', 'React Native', 'Supabase', 'Node.js'],
}

// LinkedIn first, the rest from linktr.ee/erickos007. `live` = which platform shows LIVE while a stream is running.
export const socials: { id: SocialId; label: string; href: string; live?: 'twitch' | 'kick' }[] = [
  { id: 'linkedin', label: 'LinkedIn', href: 'https://www.linkedin.com/in/erikkarasek' },
  { id: 'kick', label: 'Kick', href: 'https://kick.com/erickos007', live: 'kick' },
  { id: 'twitch', label: 'Twitch', href: 'https://www.twitch.tv/erickos007', live: 'twitch' },
  { id: 'youtube', label: 'YouTube', href: 'https://www.youtube.com/channel/UCLxpYwapavqjQy9vtq5KM3g' },
  { id: 'tiktok', label: 'TikTok', href: 'https://www.tiktok.com/@erickos007' },
  { id: 'tiktok', label: 'Fashion TikTok', href: 'https://www.tiktok.com/@erikkarasek' },
  { id: 'instagram', label: 'Instagram', href: 'https://www.instagram.com/erikkarasek/' },
  { id: 'donate', label: 'Donate', href: 'https://streamelements.com/erickos007/tip' },
]

export type Skill = { name: string; category: string; level: string }
export type Job = { role: string; company: string; when: string; points: string[]; current?: boolean }
// `downloads`: the card shows Mac/Windows buttons for the latest nexus-grind-releases build instead of being one big link.
// `study`: link to a case study page for the project.
// `video`: a 16:9 film played inside the card, with `image` as its poster. Made by scripts/films (Clutch has its own).
export type Project = { title: string; description: string; tags: string[]; image: string; video?: string; link?: string; downloads?: boolean; study?: string }

/** `chat`: the proof is the assistant on this very page, so the card opens it instead of linking away. */
export type Help = { title: string; text: string; proof: { label: string; href: string }[]; chat?: string }

export const CHANNELS = { twitch: 'erickos007', kick: 'erickos007', youtube: 'https://www.youtube.com/channel/UCLxpYwapavqjQy9vtq5KM3g' }

export type Content = {
  meta: { title: string; description: string }
  nav: { about: string; experience: string; skills: string; projects: string; contact: string; symbiote: string; menu: string; soundOn: string; soundOff: string }
  loader: string
  hero: { tagline: string; cta: string; cv: string; cvHref: string }
  marquee: string[]
  about: { label: string; paragraphs: string[]; stack: string; source: string; certs: { heading: string; items: { title: string; subtitle: string }[] } }
  experience: { label: string; title: string; now: string; items: Job[] }
  eggs: { venomOn: string; venomOff: string }
  skills: { label: string; title: string; items: Skill[] }
  projects: { label: string; title: string; study: string; items: Project[] }
  help: { label: string; title: string; proof: string; items: Help[]; note: string; cta: string }
  downloads: { mac: string; win: string; macHint: string; all: string }
  live: { label: string; title: string; openOn: string }
  clips: { label: string; title: string; channel: string; fallback: string }
  contact: {
    label: string
    title: string
    name: string
    email: string
    message: string
    namePh: string
    emailPh: string
    messagePh: string
    send: string
    sending: string
    sent: string
    sentNote: string
    failed: string
    /** What the server refused, by the code functions/api/contact.ts sends back. */
    errors: Record<ContactError, string>
    offline: string
    /** Followed by the link to /privacy/. */
    privacyNote: string
    subject: (name: string) => string
    socials: string
    liveNow: string
  }
  chat: {
    open: string
    close: string
    title: string
    intro: string
    suggestions: string[]
    placeholder: string
    send: string
    thinking: string
    failed: string
    /** Shown instead of an error when the model is unavailable and the widget answers by itself. */
    offline: string
    offlineNone: string
    linkProjects: string
    linkCv: string
    linkContact: string
    note: string
  }
  privacy: { link: string }
}

const IMG = '/img/projects'
const ADV = { cs: 'Pokročilý', en: 'Advanced' }
const PRO = { cs: 'Zkušený', en: 'Proficient' }

const skills = (l: Lang): Skill[] => [
  { name: 'React / Vite', category: 'Frontend', level: ADV[l] },
  { name: 'TypeScript', category: l === 'cs' ? 'Jazyky' : 'Languages', level: ADV[l] },
  { name: 'Tauri & Rust', category: 'Desktop', level: PRO[l] },
  { name: 'React Native & Expo', category: l === 'cs' ? 'Mobil' : 'Mobile', level: ADV[l] },
  { name: 'Swift & SwiftUI', category: l === 'cs' ? 'Apple platformy' : 'Apple platforms', level: PRO[l] },
  { name: 'Supabase & PostgreSQL', category: 'Backend', level: PRO[l] },
  { name: 'Python & Flask', category: 'Backend', level: PRO[l] },
  { name: l === 'cs' ? 'AI agenti (volání nástrojů)' : 'AI agents (tool calling)', category: 'AI', level: PRO[l] },
  { name: l === 'cs' ? 'Workers AI & LLM API' : 'Workers AI & LLM APIs', category: 'AI', level: PRO[l] },
  { name: 'Web scraping', category: 'Data', level: PRO[l] },
  { name: 'Node.js & pnpm', category: l === 'cs' ? 'Nástroje' : 'Tooling', level: ADV[l] },
  { name: l === 'cs' ? 'Unit testy' : 'Unit testing', category: l === 'cs' ? 'Kvalita' : 'Quality', level: PRO[l] },
  { name: l === 'cs' ? 'GSAP animace' : 'GSAP animations', category: 'Frontend', level: PRO[l] },
  { name: 'Git & GitHub', category: l === 'cs' ? 'Nástroje' : 'Tooling', level: ADV[l] },
  { name: l === 'cs' ? 'Automatické testy (Playwright, Newman)' : 'Automated tests (Playwright, Newman)', category: l === 'cs' ? 'Kvalita' : 'Quality', level: PRO[l] },
  { name: 'UI/UX design', category: 'Design', level: PRO[l] },
]

export const content: Record<Lang, Content> = {
  cs: {
    meta: {
      title: 'Erik Karásek | junior vývojář, AI automatizace',
      description: 'Portfolio Erika Karáska. Appky pro počítač, mobil i web. Patnáct vlastních projektů v Reactu, TypeScriptu, Rustu a na Cloudflare, u většiny i popis, jak vznikly.',
    },
    nav: { about: 'O mně', experience: 'Zkušenosti', skills: 'Dovednosti', projects: 'Projekty', contact: 'Kontakt', symbiote: 'Symbiote mode', menu: 'Menu', soundOn: 'Vypnout zvuk', soundOff: 'Zapnout zvuk' },
    loader: 'Nasazuju masku',
    hero: { tagline: 'Tvůj přátelský sousedský vývojář', cta: 'Prozkoumat projekty', cv: 'Životopis.pdf', cvHref: '/cv/erik-karasek-zivotopis.pdf' },
    marquee: ['AI agenti', 'AI automatizace', 'Full stack', 'React & TypeScript', 'React Native', 'Desktop appky', 'UI/UX design'],
    about: {
      label: 'Za maskou',
      paragraphs: [
        'Ahoj, jsem Erik. Dělám appky pro počítač, mobil i web a nejvíc mě baví, když si můžu udělat všechno sám, od logiky až po to, jak to vypadá. Nejvíc práce mám ve Wispu, řídicím panelu nad mými AI agenty, který mi žije v notchi Macu a v iPhonu. Vedle něj je Nexus Grind, tracker produktivity, ve kterém ti za splněné úkoly roste sakura.',
        'Pro sebe jsem si udělal taky LoL Stats, kde si procházím svoje ranked hry, a Monster Watch, který hlídá, kde je zrovna Monster ve slevě. Dávám do svých appek AI tam, kde ušetří rutinu, a na tomhle webu ti vpravo dole odpoví asistent, který zná moje projekty. Poslední dobou mě chytlo stavět věci od nuly, abych viděl dovnitř: vlastní databázi v Rustu, vlastní jazykový model a ovládání Macu rukou před kamerou. Večer občas streamuju League of Legends a Overwatch, hlavně na Kicku.',
        'Teď hledám práci v AI automatizaci nebo vývoji. Jestli máš něco, co by mi sedělo, ozvi se dole přes formulář.',
      ],
      stack: 'Co používám nejvíc',
      source: 'Kód tohoto webu na GitHubu',
      certs: {
        heading: 'Certifikáty',
        items: [{ title: 'Cambridge English First', subtitle: 'FCE, úroveň B2' }],
      },
    },
    experience: {
      label: 'Kariéra',
      title: 'Zkušenosti.',
      now: 'Teď',
      items: [
        {
          role: 'Analytik / Tester',
          company: 'Unicorn · ENTSO-E Transparency Platform · Hradec Králové',
          when: 'červenec – listopad 2026',
          points: ['Psal jsem testovací scénáře pro datová rozšíření platformy a testoval je na DEV prostředí.', 'Tickety a postupy jsem vedl v Jira, scénáře jsme revidovali se seniorními testery.'],
        },
        {
          role: 'ICT Technik L1',
          company: 'BEDNAR FMT s.r.o. · Rychnov nad Kněžnou',
          when: 'duben – červen 2026',
          points: ['Bral jsem helpdesk první úrovně v Jira a diagnostikoval i měnil hardware.', 'Připravoval jsem stanice s Windows, přidával je do Active Directory a pomáhal lidem na dálku přes RDP a TeamViewer.', 'Staral jsem se i o síť. Přepojoval jsem ethernetové kabely v rozvaděči, propojoval patch panely se switchi a hledal, proč zásuvka nebo Wi-Fi nejedou.'],
        },
        {
          role: 'Odborná stáž, 3D grafika',
          company: 'Erasmus+ · Německo',
          when: '2024',
          points: ['Dělal jsem 3D modely, textury a jednoduché animace v Blenderu.'],
        },
      ],
    },
    eggs: { venomOn: 'Symbiote se probudil 🕷️', venomOff: 'Symbiote usnul' },
    skills: { label: 'Arzenál', title: 'Technické dovednosti.', items: skills('cs') },
    projects: {
      label: 'Na čem pracuju',
      title: 'Projekty.',
      study: 'Víc o projektu',
      items: [
        {
          title: 'Wisp',
          description:
            'Řídicí panel nad mými AI agenty. Každý agent je postavička a její obličej ukazuje, jestli pracuje, spí, spadla, nebo na mě čeká. Na Macu žije v notchi a vidíš jeho kroky živě, včetně dotazu, jestli smí spustit příkaz. To samé mám v iPhonu ve widgetech a v Dynamic Islandu, mezi oběma je Cloudflare relay. Vedle sebe vidím Claude, ChatGPT, Gemini i Groka a kolik mi u kterého zbývá z limitu. Dokud agenti pracují, drží Mac vzhůru, i se zavřeným víkem. Postavičky si upravuju na Macu i v telefonu a žijí: točí se, cukají ušima a když agent dodělá úkol, udělají kotrmelec. Úkol, který mu večer napíšu do Telegramu, udělá Claude přes noc a ráno čeká jako draft PR.',
          tags: ['Tauri', 'Rust', 'SwiftUI', 'TypeScript', 'Cloudflare Workers', 'D1'],
          image: `${IMG}/wisp.webp`,
          video: '/video/wisp-cs.mp4',
          link: 'https://github.com/ErikKarasek/wisp',
          study: '/wisp/',
        },
        {
          title: 'Automatizace',
          description:
            'Pár AI agentů, kteří za mě dělají rutinu kolem hledání práce a mých projektů. V noci sepíšou, co jsem udělal, a zkontrolují nový kód, přes den hlídají poštu od firem a ráno pošlou přehled nových nabídek. Všechno chodí do Telegramu s tlačítky a nic se nezmění, dokud to neschválím. Když spadne web nebo se některá úloha neozve, dá mi vědět.',
          tags: ['Node.js', 'Claude', 'Telegram Bot API', 'Cloudflare Workers', 'IMAP'],
          image: `${IMG}/automation.webp`,
          video: '/video/automation-cs.mp4',
          study: '/automation/',
        },
        {
          title: 'Job Tracker',
          description:
            'Nástěnka na hledání práce, která si nabídky hledá sama. Každé ráno projde inzeráty na Jobs.cz i otevřená data Úřadu práce, levnější AI model je předtřídí a přísnější přeměří ty nadějné podle toho, co mi v požadavcích chybí. Ke každé nabídce umí složit životopis na míru a před pohovorem projde web firmy a napíše přípravu. Běží to celé na Cloudflare a po každé změně kódu se samo otestuje.',
          tags: ['React', 'TypeScript', 'Hono', 'Cloudflare D1', 'Gemini API'],
          image: `${IMG}/jobtracker.webp`,
          video: '/video/job-tracker-cs.mp4',
          link: 'https://job-tracker-10s.pages.dev',
          study: '/job-tracker/',
        },
        {
          title: 'Wisp Link',
          description:
            'Mac a počítač s Windows jako jeden. Myš přejede přes okraj obrazovky rovnou na druhý počítač, zkopírovaný text se objeví na obou a soubory pošlu napřímo. Druhou obrazovku si můžu otevřít v okně a ovládat ji. Funguje to oběma směry, jen po domácí síti, šifrovaně a bez účtu i serveru. Spáruje se jednou šestimístným kódem.',
          tags: ['Rust', 'Tauri', 'ScreenCaptureKit', 'Win32', 'WebCodecs'],
          image: `${IMG}/wisp-link.webp`,
          video: '/video/wisp-link-cs.mp4',
        },
        {
          title: 'Wisp Studio',
          description:
            'Jedno místo pro správu několika účtů s krátkými videi. Video tam zkontroluju, sestříhám, otitulkuju a pošlu na YouTube, TikTok nebo Instagram. Claude navrhne název, popisek i náhled a video ohodnotí, ale schvaluju já, klidně z Telegramu. Montáže umí stříhat do rytmu hudby. Sleduje zhlédnutí a jednou týdně pošle přehled, co fungovalo.',
          tags: ['Tauri', 'React', 'Python', 'SQLite', 'ffmpeg', 'Claude'],
          image: `${IMG}/wisp-studio.webp`,
          video: '/video/wisp-studio-cs.mp4',
        },
        {
          title: 'Kick Clips',
          description:
            'Dělá z mých streamů na Kicku hotová krátká videa. Když někdo v chatu napíše !clip, během pár minut je z toho vertikální video s titulky. V Overwatch umí poznat víc zásahů za sebou rovnou z obrazu a udělat klip i bez příkazu. Nic nejde ven samo, klipy čekají na schválení ve Wisp Studiu.',
          tags: ['Python', 'ffmpeg', 'whisper.cpp', 'Claude'],
          image: `${IMG}/kick-clips.webp`,
          video: '/video/kick-clips-cs.mp4',
        },
        {
          title: 'Wisp Buddy',
          description:
            'Postavička z rodiny Wispu, která mi žije na ploše Macu. Chodí po spodku obrazovky, vyskakuje na okna a veze se s nimi, dá se chytit a hodit. Povídá si se mnou přes Gemini, pamatuje si připomínky, které mi přijdou i na telefon, a když mi běží Wisp, hlásí, co dělají agenti.',
          tags: ['Tauri', 'Rust', 'TypeScript', 'Gemini API', 'CoreGraphics'],
          image: `${IMG}/wispbuddy.webp`,
          video: '/video/wisp-buddy-cs.mp4',
          link: 'https://github.com/ErikKarasek/wisp-buddy',
          study: '/wisp-buddy/',
        },
        {
          title: 'Nexus Grind',
          description:
            'Aplikace pro Mac a Windows, která hlídá úkoly, návyky, spánek i ranked hry v LoLku. Za každou splněnou věc ti roste sakura. Funguje i bez účtu, a když se přihlásíš, data se synchronizují přes cloud.',
          tags: ['React', 'Tauri', 'Rust', 'Supabase'],
          image: `${IMG}/nexusgrind.webp`,
          video: '/video/nexus-grind-cs.mp4',
          downloads: true,
          study: '/nexus-grind/',
        },
        {
          title: 'Clutch',
          description:
            'Ovládání Macu holou rukou před kamerou. Ukazovák vede kurzor, štípnutí palcem a ukazovákem klikne, plochá dlaň scrolluje a mávnutí přepne plochu. Sledování ruky počítá sám Mac přes Vision, takže se nic nestahuje, nic neposílá ven a nepotřebuje to žádný účet. V rohu obrazovky je malý panel s kostrou ruky a čísly, podle kterých se appka rozhodla.',
          tags: ['Swift', 'Vision', 'macOS', 'CoreGraphics'],
          image: `${IMG}/clutch.webp`,
          video: '/video/clutch-cs.mp4',
        },
        {
          title: 'Rust SQL Engine',
          description:
            'Vlastní databáze a SQL server napsaný od nuly v Rustu, bez jediné knihovny. Chtěl jsem vidět dovnitř věci, nad kterou mám postavenou většinu projektů. Mluví protokolem Postgresu, takže se k ní připojí normální psql. Umí transakce s logem, indexy, JOIN i GROUP BY, a plánovač si vybírá cestu podle statistik. Kdo čte, nečeká na toho, kdo zapisuje. Najít jeden klíč ze sta tisíc stojí tři čtení stránky.',
          tags: ['Rust', 'SQL', 'B-tree', 'Postgres protocol'],
          image: `${IMG}/rust-sql-engine.webp`,
          video: '/video/rust-sql-engine-cs.mp4',
        },
        {
          title: 'Tiny LM',
          description:
            'Malý jazykový model napsaný od nuly. Žádné stažené váhy, žádné API, jen PyTorch. Má 11 milionů parametrů. Jen na textu z mých repozitářů se dostal na 1,491 bitu na bajt, s přidaným cizím open source kódem na 1,445. Cestou jsem našel dvě chyby ve vlastním měření a čísla opravil. A změřil jsem, proč čeština stojí skoro dvakrát víc tokenů než angličtina: nemůže za to jazyk, ale rozpočet slovníku.',
          tags: ['Python', 'PyTorch', 'Transformer', 'BPE'],
          image: `${IMG}/tiny-lm.webp`,
          video: '/video/tiny-lm-cs.mp4',
        },
        {
          title: 'LoL Stats',
          description:
            'Moje statistiky z ranked her přes Riot API. Tierlist šampionů podle winrate a KDA, statistiky podle pozice, historie her a detail zápasu jako na op.gg. Klíč k API zůstává jen v prohlížeči.',
          tags: ['JavaScript', 'Riot API', 'Chart.js', 'Cloudflare Workers'],
          image: `${IMG}/lolstats.webp`,
          video: '/video/lol-stats-cs.mp4',
          link: 'https://lolstats.erikkarasek2005.workers.dev',
          study: '/lol-stats/',
        },
        {
          title: 'Monster Watch',
          description:
            'Hlídá, kde je Monster zrovna v akci. Všech 20 příchutí na jedné obrazovce, každá s cenou z aktuálních letáků. Slevy z kupi.cz stahuje backend v Pythonu.',
          tags: ['React Native', 'Expo', 'Python', 'Flask'],
          image: `${IMG}/monsterwatch.webp`,
          video: '/video/monster-watch-cs.mp4',
          link: 'https://monster-watch.onrender.com',
          study: '/monster-watch/',
        },
        {
          title: 'GitHub Reels',
          description:
            'Projde GitHub Trending a AI novinky, seřadí je podle toho, co má šanci zaujmout, a nechá model napsat scénáře na krátká videa v češtině. Hotové scénáře i zdroje si otevřu v mobilu na webu, který se nasadí spolu s nimi. Ranní běh mám teď vypnutý, protože reely netočím a zbytečně to ujídalo denní limity modelů. Web jede dál a spustit se to dá kdykoliv ručně.',
          tags: ['Node.js', 'Claude', 'Web scraping', 'Cloudflare Workers', 'PWA'],
          image: `${IMG}/reels.webp`,
          video: '/video/github-reels-cs.mp4',
          link: 'https://github.com/ErikKarasek/github-reels',
        },
        {
          title: 'Subscription Tracker',
          description:
            'Přehled všeho, co ti měsíčně odchází z účtu. Jednou denně se program sám probudí, posune datum další platby a pošle e-mail o tom, co se blíží nebo co dlouho nepoužíváš. Screenshot platby za tebe přečte AI model na Cloudflare.',
          tags: ['React', 'Hono', 'Cloudflare Workers', 'D1', 'Workers AI'],
          image: `${IMG}/subscriptions.webp`,
          video: '/video/subscription-tracker-cs.mp4',
          link: 'https://github.com/ErikKarasek/subscription-tracker',
          study: '/subscriptions/',
        },
        {
          title: 'Nexus Grind Mobile',
          description:
            'Nexus Grind pro iPhone a Android. Propojí se s Apple Health a Health Connect, úkoly propíše do kalendáře a připomínky tě hodí rovnou na správnou obrazovku.',
          tags: ['React Native', 'Expo', 'iOS', 'Android'],
          image: `${IMG}/nexusgrind-mobile.webp`,
          video: '/video/nexus-grind-mobile-cs.mp4',
        },
      ],
    },
    help: {
      label: 'Co umím postavit',
      title: 'S čím ti pomůžu.',
      proof: 'Jak to vypadá',
      items: [
        {
          title: 'Rutina, co běží sama',
          text: 'Hlídání pošty, ranní přehled nebo zpráva, když něco spadne. Chodí to do Telegramu a důležité věci schvaluješ ty.',
          proof: [{ label: 'Automatizace', href: '/automation/' }],
        },
        {
          title: 'Appka místo tabulky',
          text: 'Když už se v Excelu nikdo nevyzná, dá se z něj udělat appka do prohlížeče. Hlídá termíny a připomene se sama.',
          proof: [
            { label: 'Job Tracker', href: '/job-tracker/' },
            { label: 'Subscription Tracker', href: '/subscriptions/' },
          ],
        },
        {
          title: 'AI asistent na web',
          text: 'Odpovídá lidem podle toho, co na webu opravdu je. Když něco neví, nabídne jim kontakt.',
          proof: [],
          chat: 'Vyzkoušej ho tady',
        },
      ],
      note: 'Řešíš něco podobného? Napiš mi, co ti bere nejvíc času.',
      cta: 'Napsat mi',
    },
    downloads: {
      mac: 'macOS',
      win: 'Windows',
      macHint: 'Verze pro Mac je pro čipy M1 a novější. Při prvním spuštění klikni pravým tlačítkem a zvol Otevřít.',
      all: 'Všechny verze',
    },
    live: { label: 'Právě živě', title: 'Stream.', openOn: 'Otevřít na' },
    clips: { label: 'Ze streamů', title: 'Klipy.', channel: 'Celý kanál', fallback: 'Klip ze streamu' },
    contact: {
      label: 'Ozvi se',
      title: 'Kontakt.',
      name: 'Tvoje jméno',
      email: 'Tvůj e-mail',
      message: 'Zpráva',
      namePh: 'Peter Parker',
      emailPh: 'peter@stark.com',
      messagePh: 'Napiš, co potřebuješ…',
      send: 'Odeslat zprávu',
      sending: 'Střílím pavučinu…',
      sent: 'Thwip! Odesláno ✓',
      sentNote: 'Díky! Zpráva dorazila, ozvu se co nejdřív.',
      failed: 'Zprávu se nepodařilo odeslat. Zkus to prosím znovu.',
      errors: {
        spam: 'Neprošlo ověření, že jsi člověk. Potvrď ho pod zprávou a zkus to znovu.',
        missing: 'Vyplň prosím e-mail i zprávu.',
        email: 'Ta e-mailová adresa nevypadá správně.',
        tooLong: 'Zpráva je moc dlouhá, zkus ji prosím zkrátit.',
        unavailable: 'Zprávu se teď nepodařilo odeslat. Zkus to prosím později.',
      },
      offline: 'Nepodařilo se spojit se serverem. Jsi online?',
      privacyNote: 'Údaje použiju jen k odpovědi.',
      subject: (name) => `Zpráva z portfolia${name ? ` od ${name}` : ''}`,
      socials: 'Najdeš mě i tady',
      liveNow: 'Právě streamuju',
    },
    chat: {
      open: 'Zeptej se na Erika',
      close: 'Zavřít chat',
      title: 'Zeptej se na Erika',
      intro: 'Ahoj! Jsem AI asistent. Zeptej se mě na Erikovy projekty, zkušenosti nebo dovednosti.',
      suggestions: ['Na čem teď pracuje?', 'Jaký je jeho největší projekt?', 'Jaké technologie používá?'],
      placeholder: 'Napiš otázku…',
      send: 'Odeslat',
      thinking: 'Přemýšlím…',
      failed: 'Teď neodpovím. Zkus to později, nebo Erikovi napiš přes kontaktní formulář.',
      offline: 'AI teď mlčí (nejspíš došel denní limit), tak ti odpovím rovnou z webu:',
      offlineNone: 'AI teď mlčí, nejspíš došel denní limit, zkus to zítra. Mezitím tě nasměruju:',
      linkProjects: 'Projekty',
      linkCv: 'Životopis (PDF)',
      linkContact: 'Napsat Erikovi',
      note: 'Odpovídá AI podle obsahu webu, může se splést.',
    },
    privacy: { link: 'Ochrana soukromí' },
  },
  en: {
    meta: {
      title: 'Erik Karásek | junior developer, AI automation',
      description: "Erik Karásek's portfolio. Desktop, mobile and web apps. Fifteen projects of my own in React, TypeScript, Rust and on Cloudflare, most with a write-up of how they were built.",
    },
    nav: { about: 'About', experience: 'Experience', skills: 'Skills', projects: 'Projects', contact: 'Contact', symbiote: 'Symbiote mode', menu: 'Menu', soundOn: 'Mute sound', soundOff: 'Turn sound on' },
    loader: 'Suiting up',
    hero: { tagline: 'Your friendly neighborhood developer', cta: 'Explore projects', cv: 'Resume.pdf', cvHref: '/cv/erik-karasek-resume.pdf' },
    marquee: ['AI agents', 'AI automation', 'Full stack', 'React & TypeScript', 'React Native', 'Desktop apps', 'UI/UX design'],
    about: {
      label: 'Behind the mask',
      paragraphs: [
        "Hey, I'm Erik. I build apps for desktop, mobile and the web, and I like doing the whole thing myself, from the logic to how it looks. Most of my work goes into Wisp, a dashboard for my AI agents that lives in the Mac's notch and on my iPhone. Next to it is Nexus Grind, a productivity tracker where a sakura tree grows as you finish your tasks.",
        'I also made LoL Stats to go through my ranked games, and Monster Watch, which tells me where Monster is on sale. I put AI into my apps where it takes routine work off my hands, and the assistant in the bottom right of this site knows my projects and will answer your questions. Lately I have been building things from scratch to see inside them: my own database in Rust, my own language model, and hand control for the Mac through the webcam. In the evenings I sometimes stream League of Legends and Overwatch, mostly on Kick.',
        "I'm now looking for a job in AI automation or development. If you have something that fits, get in touch through the form below.",
      ],
      stack: 'What I use most',
      source: "This site's code on GitHub",
      certs: {
        heading: 'Certificates',
        items: [{ title: 'Cambridge English First', subtitle: 'FCE, level B2' }],
      },
    },
    experience: {
      label: 'Career',
      title: 'Experience.',
      now: 'Now',
      items: [
        {
          role: 'Analyst / Tester',
          company: 'Unicorn · ENTSO-E Transparency Platform · Hradec Králové',
          when: 'July – November 2026',
          points: ['I wrote test cases for data extensions of the platform and ran them on the DEV environment.', 'Tickets and processes lived in Jira, and we reviewed scenarios with senior testers.'],
        },
        {
          role: 'ICT Technician L1',
          company: 'BEDNAR FMT s.r.o. · Rychnov nad Kněžnou',
          when: 'April – June 2026',
          points: ['I ran first-level helpdesk in Jira, and diagnosed and replaced hardware.', 'I set up Windows workstations, added them to Active Directory and helped people remotely over RDP and TeamViewer.', 'I looked after the network too. I patched ethernet cables in the rack, wired patch panels to switches and traced why a socket or the Wi-Fi had gone dead.'],
        },
        {
          role: 'Internship, 3D graphics',
          company: 'Erasmus+ · Germany',
          when: '2024',
          points: ['I made 3D models, textures and simple animations in Blender.'],
        },
      ],
    },
    eggs: { venomOn: 'The symbiote woke up 🕷️', venomOff: 'The symbiote fell asleep' },
    skills: { label: 'Arsenal', title: 'Technical skills.', items: skills('en') },
    projects: {
      label: 'What I work on',
      title: 'Projects.',
      study: 'More about it',
      items: [
        {
          title: 'Wisp',
          description:
            'A dashboard for my AI agents. Each agent is a character whose face shows whether it is working, asleep, failed or waiting for me. On the Mac it lives in the notch, where its steps arrive live and it asks before running a command. The same state is on my iPhone, in widgets and the Dynamic Island, with a Cloudflare relay in between. Claude, ChatGPT, Gemini and Grok sit side by side, with what is left of each limit. While the agents work, it keeps the Mac awake, lid closed or not. I edit the characters on the Mac or the phone, and they are alive: they spin, twitch their ears and do a somersault when an agent finishes a task. A task I send it on Telegram in the evening, Claude does overnight, and it waits as a draft PR in the morning.',
          tags: ['Tauri', 'Rust', 'SwiftUI', 'TypeScript', 'Cloudflare Workers', 'D1'],
          image: `${IMG}/wisp.webp`,
          video: '/video/wisp-en.mp4',
          link: 'https://github.com/ErikKarasek/wisp',
          study: '/wisp/',
        },
        {
          title: 'Automation',
          description:
            'A few AI agents that handle the routine around my job hunt and projects. At night they write up what I did and check the new code, during the day they watch for replies from companies, and in the morning they send a digest of new postings. Everything arrives in Telegram with buttons, and nothing changes until I approve it. If a site goes down or a job does not run, I get told.',
          tags: ['Node.js', 'Claude', 'Telegram Bot API', 'Cloudflare Workers', 'IMAP'],
          image: `${IMG}/automation.webp`,
          video: '/video/automation-en.mp4',
          study: '/automation/',
        },
        {
          title: 'Job Tracker',
          description:
            'A board for a job hunt that finds the postings itself. Every morning it reads Jobs.cz and the Labour Office\'s open data, a cheaper AI model sorts what it finds and a stricter one re-measures the promising ones against the requirements I do not meet. It can fit the résumé to any posting, and before an interview it reads the company\'s site and writes a prep brief. All of it runs on Cloudflare and tests itself after every change to the code.',
          tags: ['React', 'TypeScript', 'Hono', 'Cloudflare D1', 'Gemini API'],
          image: `${IMG}/jobtracker.webp`,
          video: '/video/job-tracker-en.mp4',
          link: 'https://job-tracker-10s.pages.dev',
          study: '/job-tracker/',
        },
        {
          title: 'Wisp Link',
          description:
            'A Mac and a Windows PC used as one. The mouse moves over the screen edge straight onto the other computer, copied text shows up on both, and files go across directly. I can also open the other screen in a window and control it. It works both ways, over the home network only, encrypted, with no account and no server. Pairing takes a six digit code, once.',
          tags: ['Rust', 'Tauri', 'ScreenCaptureKit', 'Win32', 'WebCodecs'],
          image: `${IMG}/wisp-link.webp`,
          video: '/video/wisp-link-en.mp4',
        },
        {
          title: 'Wisp Studio',
          description:
            'One place to run several short-video accounts. I review a video there, cut it, caption it and send it to YouTube, TikTok or Instagram. Claude suggests the title, caption and cover and scores the video, but I approve it, from Telegram if I like. It can cut montages to the beat. It tracks views and sends a weekly summary of what worked.',
          tags: ['Tauri', 'React', 'Python', 'SQLite', 'ffmpeg', 'Claude'],
          image: `${IMG}/wisp-studio.webp`,
          video: '/video/wisp-studio-en.mp4',
        },
        {
          title: 'Kick Clips',
          description:
            'Turns my Kick streams into finished short videos. When someone types !clip in the chat, a vertical video with captions is ready within minutes. In Overwatch it can spot a run of kills from the picture and make the clip without being asked. Nothing goes out by itself: clips wait for approval in Wisp Studio.',
          tags: ['Python', 'ffmpeg', 'whisper.cpp', 'Claude'],
          image: `${IMG}/kick-clips.webp`,
          video: '/video/kick-clips-en.mp4',
        },
        {
          title: 'Wisp Buddy',
          description:
            'A character from Wisp\'s family that lives on my Mac\'s desktop. It walks along the bottom of the screen, jumps onto windows and rides along with them, and can be picked up and thrown. It chats through Gemini, keeps reminders that reach my phone too, and when Wisp runs it tells me what the agents are doing.',
          tags: ['Tauri', 'Rust', 'TypeScript', 'Gemini API', 'CoreGraphics'],
          image: `${IMG}/wispbuddy.webp`,
          video: '/video/wisp-buddy-en.mp4',
          link: 'https://github.com/ErikKarasek/wisp-buddy',
          study: '/wisp-buddy/',
        },
        {
          title: 'Nexus Grind',
          description:
            'A productivity tracker for Mac and Windows. It keeps track of tasks, habits, sleep and even your LoL ranked games, and a sakura tree grows with everything you get done. It works without an account, and once you sign in, your data syncs through the cloud.',
          tags: ['React', 'Tauri', 'Rust', 'Supabase'],
          image: `${IMG}/nexusgrind.webp`,
          video: '/video/nexus-grind-en.mp4',
          downloads: true,
          study: '/nexus-grind/',
        },
        {
          title: 'Clutch',
          description:
            'Controlling a Mac with a bare hand in front of the webcam. The index finger moves the cursor, a thumb-and-index pinch clicks, a flat hand scrolls and a sideways flick switches desktop. The Mac does the hand tracking itself through Vision, so nothing is downloaded, nothing leaves the machine and no account is needed. A small panel in the corner shows the skeleton it sees and the numbers behind each decision.',
          tags: ['Swift', 'Vision', 'macOS', 'CoreGraphics'],
          image: `${IMG}/clutch.webp`,
          video: '/video/clutch-en.mp4',
        },
        {
          title: 'Rust SQL Engine',
          description:
            'A database and SQL server written from scratch in Rust, with no dependencies at all. I wanted to see inside the thing most of my projects are built on top of. It speaks the Postgres wire protocol, so a regular psql connects to it. It has transactions with a log, indexes, JOIN and GROUP BY, and a planner that picks its path from statistics. Readers do not wait for a writer. Finding one key out of a hundred thousand costs three page reads.',
          tags: ['Rust', 'SQL', 'B-tree', 'Postgres protocol'],
          image: `${IMG}/rust-sql-engine.webp`,
          video: '/video/rust-sql-engine-en.mp4',
        },
        {
          title: 'Tiny LM',
          description:
            'A small language model written from scratch. No downloaded weights, no API, just PyTorch. It has 11 million parameters. On text from my own repositories alone it reached 1.491 bits per byte, and 1.445 with open source code by others mixed in. Along the way I found two bugs in my own measurements and corrected the numbers. I also measured why Czech costs almost twice as many tokens as English: the language is not to blame, the vocabulary budget is.',
          tags: ['Python', 'PyTorch', 'Transformer', 'BPE'],
          image: `${IMG}/tiny-lm.webp`,
          video: '/video/tiny-lm-en.mp4',
        },
        {
          title: 'LoL Stats',
          description:
            'My ranked stats from the Riot API. A champion tier list by win rate and KDA, stats per lane, match history and a match view like on op.gg. The API key stays in your browser.',
          tags: ['JavaScript', 'Riot API', 'Chart.js', 'Cloudflare Workers'],
          image: `${IMG}/lolstats.webp`,
          video: '/video/lol-stats-en.mp4',
          link: 'https://lolstats.erikkarasek2005.workers.dev',
          study: '/lol-stats/',
        },
        {
          title: 'Monster Watch',
          description:
            'Shows where Monster Energy is on sale. All 20 flavours on one screen, each with its price from the current store flyers. A Python backend pulls the deals from kupi.cz.',
          tags: ['React Native', 'Expo', 'Python', 'Flask'],
          image: `${IMG}/monsterwatch.webp`,
          video: '/video/monster-watch-en.mp4',
          link: 'https://monster-watch.onrender.com',
          study: '/monster-watch/',
        },
        {
          title: 'GitHub Reels',
          description:
            'It goes through GitHub Trending and the AI news, ranks them by what stands a chance of landing, and has a model write short-video scripts in Czech. The scripts and their sources open on my phone, on a site deployed alongside them. The morning run is switched off for now: I am not making reels, and it was eating the daily model limits for nothing. The site is still up and a run can be started by hand any time.',
          tags: ['Node.js', 'Claude', 'Web scraping', 'Cloudflare Workers', 'PWA'],
          image: `${IMG}/reels.webp`,
          video: '/video/github-reels-en.mp4',
          link: 'https://github.com/ErikKarasek/github-reels',
        },
        {
          title: 'Subscription Tracker',
          description:
            'An overview of everything leaving your account each month. Once a day the program wakes up on its own, moves the next payment date forward and emails what is due or what you never use. An AI model on Cloudflare reads a payment screenshot for you.',
          tags: ['React', 'Hono', 'Cloudflare Workers', 'D1', 'Workers AI'],
          image: `${IMG}/subscriptions.webp`,
          video: '/video/subscription-tracker-en.mp4',
          link: 'https://github.com/ErikKarasek/subscription-tracker',
          study: '/subscriptions/',
        },
        {
          title: 'Nexus Grind Mobile',
          description:
            'Nexus Grind for iPhone and Android. It connects to Apple Health and Health Connect, puts your tasks in the calendar and sends reminders that open the right screen.',
          tags: ['React Native', 'Expo', 'iOS', 'Android'],
          image: `${IMG}/nexusgrind-mobile.webp`,
          video: '/video/nexus-grind-mobile-en.mp4',
        },
      ],
    },
    help: {
      label: 'What I can build',
      title: 'How I can help.',
      proof: 'See it working',
      items: [
        {
          title: 'Routine that runs itself',
          text: 'Watching a mailbox, a morning digest, or a message when something goes down. It arrives in Telegram, and you approve anything that matters.',
          proof: [{ label: 'Automation', href: '/automation/' }],
        },
        {
          title: 'An app instead of a spreadsheet',
          text: 'When nobody can find their way around the spreadsheet any more, it can become an app in the browser. It keeps track of dates and sends its own reminders.',
          proof: [
            { label: 'Job Tracker', href: '/job-tracker/' },
            { label: 'Subscription Tracker', href: '/subscriptions/' },
          ],
        },
        {
          title: 'An AI assistant for a website',
          text: 'It answers people from what the site actually says. When it does not know, it offers them a way to get in touch.',
          proof: [],
          chat: 'Try it right here',
        },
      ],
      note: 'Dealing with something similar? Tell me what takes up most of your time.',
      cta: 'Message me',
    },
    downloads: {
      mac: 'macOS',
      win: 'Windows',
      macHint: 'The Mac build is for M1 chips and newer. The first time, right-click the app and choose Open.',
      all: 'All versions',
    },
    live: { label: 'Live right now', title: 'Stream.', openOn: 'Open on' },
    clips: { label: 'From the streams', title: 'Clips.', channel: 'The whole channel', fallback: 'Stream clip' },
    contact: {
      label: 'Get in touch',
      title: 'Contact.',
      name: 'Your name',
      email: 'Your email',
      message: 'Message',
      namePh: 'Peter Parker',
      emailPh: 'peter@stark.com',
      messagePh: 'Tell me what you need…',
      send: 'Send message',
      sending: 'Shooting a web…',
      sent: 'Thwip! Sent ✓',
      sentNote: "Thanks! Got your message, I'll get back to you soon.",
      failed: "The message couldn't be sent. Please try again.",
      errors: {
        spam: "We couldn't confirm you're human. Tick the box below your message and try again.",
        missing: 'Please fill in both your email and a message.',
        email: "That email address doesn't look right.",
        tooLong: 'The message is too long, please shorten it.',
        unavailable: "The message couldn't be sent right now. Please try again later.",
      },
      offline: "Couldn't reach the server. Are you online?",
      privacyNote: 'I use your details only to reply.',
      subject: (name) => `Portfolio message${name ? ` from ${name}` : ''}`,
      socials: 'Find me here too',
      liveNow: 'Live now',
    },
    chat: {
      open: 'Ask about Erik',
      close: 'Close chat',
      title: 'Ask about Erik',
      intro: "Hi! I'm an AI assistant. Ask me about Erik's projects, experience or skills.",
      suggestions: ['What is he working on?', "What's his biggest project?", 'Which technologies does he use?'],
      placeholder: 'Type a question…',
      send: 'Send',
      thinking: 'Thinking…',
      failed: "I can't answer right now. Try again later, or message Erik through the contact form.",
      offline: 'The AI is quiet right now (most likely the daily limit), so here it is straight from the site:',
      offlineNone: 'The AI is quiet right now, most likely the daily limit, try tomorrow. In the meantime:',
      linkProjects: 'Projects',
      linkCv: 'Resume (PDF)',
      linkContact: 'Message Erik',
      note: 'Answers come from AI, based on this site. It can be wrong.',
    },
    privacy: { link: 'Privacy' },
  },
}
