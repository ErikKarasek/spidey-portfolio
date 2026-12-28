import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import '@fontsource-variable/outfit'
import '../index.css'
import { LangProvider } from '../i18n'
import { Privacy } from './Privacy'
import { privacy } from './content'

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <LangProvider meta={{ cs: privacy.cs.meta, en: privacy.en.meta }}>
      <Privacy />
    </LangProvider>
  </StrictMode>,
)
