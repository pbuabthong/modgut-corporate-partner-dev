export function replaceSearchTexts(searchTexts: string[], replacement: string[][]) {
  const uppered = replacement.map(([from, to]) => [from.toUpperCase(), to.toUpperCase()])
  return searchTexts.map((searchText) => {
    const st = searchText.toUpperCase()
    const replacementIndex = uppered.map(([from, _]) => from).indexOf(st)
    return replacementIndex !== -1 ? uppered[replacementIndex][1] : st
  })
}
