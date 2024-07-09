// Smoothly scroll to top
export function scrollToTop() {
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

// Smoothly scroll to element
export function scrollToBottom(instant: boolean = false) {
  window.scrollTo({
    top: document.body.scrollHeight || document.documentElement.scrollHeight,
    behavior: instant ? 'instant' : 'smooth',
  })
}

// Refresh page
export function refreshPage() {
  window.location.reload()
}
