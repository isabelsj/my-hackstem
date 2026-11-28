import en from './locales/en.json';
import es from './locales/es.json';
import de from './locales/de.json';

export type Language = 'en' | 'es' | 'de';

export const translations = {
  en,
  es,
  de,
};

let currentLanguage: Language = 'en';

export const setLanguage = (lang: Language) => {
  if (translations[lang]) {
    currentLanguage = lang;
  }
};

export const getLanguage = (): Language => currentLanguage;

export const t = (key: string): string => {
  const dict = translations[currentLanguage] as Record<string, any>;
  if (key.includes('.')) {
    const parts = key.split('.');
    let val = dict;
    for (const part of parts) {
      if (!val || typeof val !== 'object') return key;
      val = val[part];
    }
    return typeof val === 'string' ? val : key;
  }
  return dict[key] || key;
};
