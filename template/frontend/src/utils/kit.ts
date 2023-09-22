export function formatTestKitCode(code: string) {
  // If code is url, get value of htid
  if (code.includes('htid=')) {
    const url = new URL(code)
    code = url.searchParams.get('htid') || ''
  }
  // Format code to 'xxxx-xxxx-xxxx-xxxx'
  try {
    code = code
      .replace(/-/g, '')
      .replace(/(.{4})/g, '$1-')
      .slice(0, -1)
  } catch (error) {}
  return code
}
