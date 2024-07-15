import i18n from '@/i18n'

interface SeparatedName {
  title?: string
  first_name: string
  middle_name: string
  last_name: string
  pref_lang?: string
  [key: string]: any
}

function t(key: string, locale: string | undefined = undefined) {
  // @ts-ignore
  if (locale === 'th') return i18n.global.t(key, key, { locale: 'th' })
  if (locale === 'en') return i18n.global.t(key, key, { locale: 'en' })
  return i18n.global.t(key)
}

export function useName() {
  function getFullname(account: SeparatedName, locale: string | undefined = undefined) {
    // There's no account, return empty string
    if (!account) return ''

    // Get first, middle, and last name
    const fn = account.first_name
    const mn = account.middle_name
    const ln = account.last_name

    // If there's no first, middle, and last name, return empty string
    if (!fn && !mn && !ln) return ''

    let fullname = ''

    // If there's no middle name, return first name and last name, else return first, middle, and last name
    if ([null, undefined, ''].includes(mn)) fullname = `${fn} ${ln}`
    else fullname = `${fn} ${mn} ${ln}`

    // If there's no title, return full name
    if (!account.title) return fullname

    // Return title and full name, if pref_lang exists, return title in that language, else return title in the current locale
    const localizedTitle = account.title.toLowerCase().replaceAll('.', '')
    const displayLanguage = account.pref_lang || locale
    if (displayLanguage === 'thai') return `${t(`nameTitle.${localizedTitle}`, 'th')} ${fullname}`
    if (displayLanguage === 'english')
      return `${t(`nameTitle.${localizedTitle}`, 'en')} ${fullname}`
    return `${t(`nameTitle.${localizedTitle}`)} ${fullname}`
  }

  function appendNameTitle(
    fullname: string | null | undefined,
    titleI18n: string | null | undefined
  ) {
    if (!fullname) return ''
    return titleI18n ? `${t(titleI18n)} ${fullname}` : fullname
  }

  return { getFullname, appendNameTitle }
}
