const menuButton = document.querySelector('.menu-toggle');
const navigation = document.querySelector('.main-nav');

if (menuButton && navigation) {
  menuButton.addEventListener('click', () => {
    const isOpen = navigation.classList.toggle('open');
    menuButton.setAttribute('aria-expanded', String(isOpen));
    menuButton.setAttribute('aria-label', isOpen ? 'Close navigation' : 'Open navigation');
    menuButton.textContent = isOpen ? '×' : '☰';
  });
}

const appointmentForm = document.querySelector('#appointment-form');
if (appointmentForm) {
  appointmentForm.addEventListener('submit', (event) => {
    event.preventDefault();
    const success = appointmentForm.querySelector('.form-success');
    success.hidden = false;
    success.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    appointmentForm.reset();
  });
}
