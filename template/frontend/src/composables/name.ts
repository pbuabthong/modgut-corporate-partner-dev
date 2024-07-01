import i18n from '@/i18n'

interface SeparatedName {
  title?: string
  first_name: string
  middle_name: string
  last_name: string
  [key: string]: any
}

function t(key: string) {
  // @ts-ignore
  return i18n.global.t(key)
}

export function useName() {
  function getFullname(account: SeparatedName) {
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

    // Return title and full name
    const localizedTitle = account.title.toLowerCase().replaceAll('.', '')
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
