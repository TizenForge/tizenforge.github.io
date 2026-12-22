const menu = document.querySelector('.menu')
const nav = document.querySelector('#nav')
function expandMenu(open) {
  menu.setAttribute('aria-expanded', String(open))
  menu.querySelector('use').setAttribute('href', open ? '#cross' : '#menu')
}
menu.hidden = false
menu.addEventListener('click', () => expandMenu(menu.getAttribute('aria-expanded') !== 'true'))
nav.addEventListener('click', () => expandMenu(false))
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
    expandMenu(false)
    menu.focus()
  }
})

const projects = [...document.querySelectorAll('.grid details')]

// The same content expands inline if JavaScript or native dialogs are unavailable.
// Only the home page has the dialog.
const modal = document.querySelector('dialog')
if (modal?.showModal) {
  const body = modal.querySelector('.project-body')
  for (const project of projects) {
    const trigger = project.querySelector('summary')
    trigger.setAttribute('aria-haspopup', 'dialog')
    trigger.addEventListener('click', event => {
      event.preventDefault()
      const heading = document.createElement('h2')
      heading.id = 'project-name'
      heading.textContent = trigger.querySelector('span').textContent
      body.replaceChildren(trigger.querySelector('img').cloneNode(), heading,
        project.querySelector('.info').cloneNode(true))
      modal.showModal()
      modal.scrollTop = 0
    })
  }
  modal.addEventListener('click', event => {
    if (event.target !== modal) return
    const box = modal.getBoundingClientRect()
    if (event.clientX < box.left || event.clientX > box.right ||
        event.clientY < box.top || event.clientY > box.bottom) modal.close()
  })
}
