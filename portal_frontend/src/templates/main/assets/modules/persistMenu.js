const registerPersistMetisMenu = (attributeName) => {
  // Get the menu with specific attribute
  let expandable_menus = document.querySelectorAll(`[${attributeName}]`)
  // Get states from local storage
  let persist_menu_states = localStorage.getItem('persist_menu')
  persist_menu_states = persist_menu_states ? JSON.parse(persist_menu_states) : {}
  // Observe and update state in local storage
  let observer = new MutationObserver((mutations) => {
    mutations.forEach((mutation) => {
      const { target } = mutation
      // Get only mutation on class attribute
      if (mutation.attributeName === 'class') {
        let element = mutation.target
        let nav_group = element.dataset.navGroup
        let is_expand = [...element.classList].includes('mm-active')
        // Update children persist state(s) if existed
        let expandable_children = element.querySelectorAll(`[${attributeName}]`)
        if (expandable_children) {
          expandable_children.forEach((child) => {
            let child_group = child.dataset.navGroup
            // Only update to match with parent state if parent state is collapse (False)
            if (!is_expand) persist_menu_states[child_group] = is_expand
          })
        }
        // Update parent persist state
        persist_menu_states[nav_group] = is_expand
      }
    })
  })
  // Apply observer to all expandable menus
  expandable_menus.forEach((menu) => {
    // Add observer
    observer.observe(menu, { attributes: true })
    // Update persist state object
    let nav_group = menu.dataset.navGroup
    if (persist_menu_states[nav_group] === undefined)
      persist_menu_states[nav_group] = [...menu.classList].includes('mm-active')
    // Update state of the menu
    let is_expand = persist_menu_states[nav_group]
    is_expand ? menu.classList.add('mm-active') : menu.classList.remove('mm-active')
  })
  // Update navbar persist states before leaving the page
  window.onbeforeunload = () => {
    localStorage.setItem('persist_menu', JSON.stringify(persist_menu_states))
  }
}

export { registerPersistMetisMenu }
