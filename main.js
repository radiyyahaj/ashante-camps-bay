// Shared header, footer and scroll reveal for every page.
// EDIT HERE: booking link, contact details and Instagram are set once for the whole site.
const SITE = {
  bookUrl: 'accommodation.html', // general Book Now goes to the flats; each flat has its own Booking.com link in accommodation.html
  email: 'admin@ummomento.co.za', // shown only as Contact Us buttons, which open an email
    instagram: '#',                // TODO
  address: ['22 Central Drive', 'Camps Bay, Cape Town, 8005']
};

const PAGES = [
  ['accommodation.html', 'Accommodation'],
  ['camps-bay.html', 'Camps Bay'],
  ['faq.html', 'FAQ'],
  ['contact.html', 'Contact Us']
];

const here = location.pathname.split('/').pop() || 'index.html';
const navLinks = PAGES.map(([h, t]) => `<li><a href="${h}"${h === here ? ' class="on"' : ''}>${t}</a></li>`).join('');

const header = document.querySelector('[data-header]');
if (header) {
  header.className = 'site-header' + (header.dataset.header === 'solid' ? ' solid' : '');
  header.innerHTML = `
    <ul class="nav">${navLinks}</ul>
    <a class="logo" href="index.html" aria-label="Ashanté Camps Bay home"><img src="img/ashante-script.png" alt="Ashanté"><span>Camps Bay</span></a>
    <div class="head-right">
      <a class="btn light" href="${SITE.bookUrl}">Book Now</a>
      <button class="menu-btn" aria-label="Open menu"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 7h18M3 12h18M3 17h18"/></svg></button>
    </div>`;
  const mob = document.createElement('nav');
  mob.className = 'mobile-nav';
  mob.innerHTML = `<button class="close" aria-label="Close menu">×</button><a href="index.html">Home</a>${PAGES.map(([h, t]) => `<a href="${h}">${t}</a>`).join('')}<a class="btn light" href="${SITE.bookUrl}">Book Now</a>`;
  document.body.appendChild(mob);
  header.querySelector('.menu-btn').onclick = () => mob.classList.add('open');
  mob.querySelector('.close').onclick = () => mob.classList.remove('open');
}

const footer = document.querySelector('[data-footer]');
if (footer) {
  footer.className = 'site-footer';
  footer.innerHTML = `
    <a class="logo" href="index.html" aria-label="Ashanté Camps Bay home"><img src="img/ashante-script.png" alt="Ashanté"><span>Camps Bay</span></a>
    <p class="tag">Luxury garden studios in the heart of Camps Bay. Secluded coastal getaway that highlights everything we value: gratitude for nature, adventure, and the joyful pursuit of a life lived fully and freely.</p>
    <ul class="nav">${PAGES.map(([h, t]) => `<li><a href="${h}">${t.replace(' Us', '')}</a></li>`).join('')}</ul>
    <hr>
    <div class="col"><h3>Contact</h3><a class="btn" href="mailto:${SITE.email}?subject=Ashant%C3%A9%20Camps%20Bay%20enquiry">Contact Us</a></div>
    <div class="col"><h3>Book Now</h3><a class="btn" href="${SITE.bookUrl}">Via Booking.com</a><br>
      <a class="ig" href="${SITE.instagram}" aria-label="Instagram"><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="#fff"/></svg></a></div>
    <div class="col"><h3>Address</h3>${SITE.address.join('<br>')}</div>
    <div class="legal"><a href="#">Privacy Policy</a><br><a href="#">Guest Disclaimer</a><br>Copyright © ${new Date().getFullYear()} Ashanté | Camps Bay
      <p class="credit">Area photographs: Wikimedia Commons (CC0, CC BY-SA 4.0, CC BY 2.0).</p></div>`;
}

document.querySelectorAll('[data-mail]').forEach(a => a.href = `mailto:${SITE.email}?subject=Ashant%C3%A9%20Camps%20Bay%20enquiry`);

// Forms open the guest's email app with their details filled in, addressed to SITE.email.
document.querySelectorAll('form[data-mailform]').forEach(f => f.addEventListener('submit', e => {
  e.preventDefault();
  const lines = [...f.querySelectorAll('input,textarea')].filter(i => i.value.trim()).map(i => `${i.placeholder.replace('*', '')}: ${i.value.trim()}`);
  location.href = `mailto:${SITE.email}?subject=${encodeURIComponent(f.dataset.mailform)}&body=${encodeURIComponent(lines.join('\n'))}`;
}));

document.querySelectorAll('[data-book]').forEach(a => { if (a.getAttribute('href') === '#') a.href = SITE.bookUrl; });

const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .12 });
document.querySelectorAll('.reveal').forEach(el => io.observe(el));
