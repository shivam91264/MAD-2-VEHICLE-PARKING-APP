<template>
  <footer class="app-footer">
    <div class="container">
      <div class="row g-4 g-lg-5 footer-main">
        <!-- Brand & About -->
        <div class="col-lg-4 col-md-12">
          <div class="brand-row mb-3">
            <div class="brand-logo" aria-hidden="true">P</div>
            <div>
              <div class="brand-name">Vehicle Parking</div>
              <div class="brand-sub">Parking Management Portal</div>
            </div>
          </div>

          <h6 class="footer-heading">About Parking</h6>
          <p class="footer-about mb-0">
            We make everyday parking easier. Whether you're heading to work,
            visiting the market, or catching up with friends, we help you find a
            safe spot nearby without the hassle.
          </p>
        </div>

        <!-- Services Links -->
        <div class="col-6 col-md-4 col-lg-2">
          <h6 class="footer-heading">Services</h6>
          <ul class="list-unstyled footer-list mb-0">
            <li>
              <router-link to="/user/dashboard" class="footer-link">
                <i class="bi bi-chevron-right link-icon" aria-hidden="true"></i>
                <span>Dashboard</span>
              </router-link>
            </li>
            <li>
              <router-link to="/user/parking" class="footer-link">
                <i class="bi bi-chevron-right link-icon" aria-hidden="true"></i>
                <span>Parkings</span>
              </router-link>
            </li>
            <li>
              <router-link to="/user/search" class="footer-link">
                <i class="bi bi-chevron-right link-icon" aria-hidden="true"></i>
                <span>Search</span>
              </router-link>
            </li>
          </ul>
        </div>

        <!-- Quick Links -->
        <div class="col-6 col-md-4 col-lg-2">
          <h6 class="footer-heading">Quick Links</h6>
          <ul class="list-unstyled footer-list mb-0">
            <li>
              <router-link to="/" class="footer-link">
                <i class="bi bi-chevron-right link-icon" aria-hidden="true"></i>
                <span>Home</span>
              </router-link>
            </li>
            <li>
              <router-link to="/user/summary" class="footer-link">
                <i class="bi bi-chevron-right link-icon" aria-hidden="true"></i>
                <span>Summary</span>
              </router-link>
            </li>
            <li>
              <router-link to="/user/about" class="footer-link">
                <i class="bi bi-chevron-right link-icon" aria-hidden="true"></i>
                <span>About</span>
              </router-link>
            </li>
          </ul>
        </div>

        <!-- Contact Info Card -->
        <div class="col-12 col-md-4 col-lg-4">
          <div class="contact-card">
            <h6 class="footer-heading mb-3">Contact Info</h6>

            <div class="contact-item">
              <div class="contact-icon" aria-hidden="true">
                <i class="bi bi-geo-alt-fill"></i>
              </div>
              <div class="min-w-0">
                <span class="contact-label">Address</span>
                <p class="contact-value mb-0">
                  Near Varaladevi Talao, Kamatghar, Bhiwandi, Maharashtra 421302
                </p>
              </div>
            </div>

            <div class="contact-item">
              <div class="contact-icon" aria-hidden="true">
                <i class="bi bi-telephone-fill"></i>
              </div>
              <div class="min-w-0">
                <span class="contact-label">Phone</span>
                <p class="contact-value mb-0">+91 7028539915</p>
              </div>
            </div>

            <div class="contact-item mb-0">
              <div class="contact-icon" aria-hidden="true">
                <i class="bi bi-envelope-fill"></i>
              </div>
              <div class="min-w-0">
                <span class="contact-label">Email</span>
                <p class="contact-value contact-email mb-0">
                  vparking@gmail.com
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Bottom Copyright Bar -->
      <div class="footer-bottom">
        <p class="copyright-text mb-0">
          &copy; {{ currentYear }} Vehicle Parking App. All Rights Reserved.
        </p>
        <p class="made-with-text mb-0">Made with ❤️.</p>
      </div>
    </div>
  </footer>
</template>

<script>
export default {
  name: 'AppFooter',
  data() {
    return {
      currentYear: new Date().getFullYear()
    }
  }
};
</script>

<style scoped>
.app-footer {
  position: relative;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
    'Helvetica Neue', Arial, sans-serif;
  color: #e2e8f0;
  background-color: #0f172a;
  background-image:
    radial-gradient(circle at 88% 12%, rgba(37, 99, 235, 0.24), transparent 46%),
    linear-gradient(165deg, #172554 0%, #0f172a 68%);
  padding: 3.75rem 0 1.65rem;
  overflow: hidden;
}

/* Crisp brand accent border along the top edge */
.app-footer::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 3px;
  background: linear-gradient(90deg, #1e3a8a 0%, #2563eb 50%, #1e3a8a 100%);
}

.footer-main {
  padding-bottom: 2.5rem;
}

/* Brand Mark */
.brand-row {
  display: flex;
  align-items: center;
  gap: 0.8rem;
}

.brand-logo {
  flex-shrink: 0;
  width: 40px;
  height: 40px;
  border-radius: 11px;
  background-color: rgba(255, 255, 255, 0.12);
  border: 1px solid rgba(255, 255, 255, 0.22);
  color: #ffffff;
  font-size: 1.2rem;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
}

.brand-name {
  font-size: 1rem;
  font-weight: 700;
  line-height: 1.2;
  color: #ffffff;
}

.brand-sub {
  font-size: 0.76rem;
  color: #bfdbfe;
  margin-top: 0.1rem;
}

/* Headings & About Copy */
.footer-heading {
  font-size: 0.76rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #ffffff;
  margin-bottom: 1rem;
}

.footer-about {
  font-size: 0.9rem;
  line-height: 1.65;
  color: #cbd5e1;
  max-width: 340px;
}

/* Navigation Lists */
.footer-list {
  display: flex;
  flex-direction: column;
  gap: 0.65rem;
}

.footer-link {
  display: inline-flex;
  align-items: center;
  gap: 0.42rem;
  font-size: 0.9rem;
  font-weight: 500;
  color: #cbd5e1;
  text-decoration: none;
  padding: 0.15rem 0;
  border-radius: 6px;
  transition: color 0.16s ease, transform 0.16s ease;
}

.link-icon {
  font-size: 0.68rem;
  color: #60a5fa;
  transition: transform 0.16s ease, color 0.16s ease;
}

.footer-link:hover {
  color: #ffffff;
  transform: translateX(3px);
}

.footer-link:hover .link-icon {
  color: #93c5fd;
  transform: translateX(2px);
}

.footer-link:focus-visible {
  outline: 2px solid #93c5fd;
  outline-offset: 4px;
  color: #ffffff;
}

/* Contact Card */
.contact-card {
  background-color: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.11);
  border-radius: 14px;
  padding: 1.25rem 1.3rem;
  height: 100%;
}

.contact-item {
  display: flex;
  align-items: flex-start;
  gap: 0.8rem;
  margin-bottom: 0.95rem;
}

.contact-icon {
  flex-shrink: 0;
  width: 34px;
  height: 34px;
  border-radius: 9px;
  background-color: rgba(37, 99, 235, 0.24);
  border: 1px solid rgba(147, 197, 253, 0.22);
  color: #bfdbfe;
  font-size: 0.88rem;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-top: 0.1rem;
}

.contact-label {
  display: block;
  font-size: 0.72rem;
  font-weight: 600;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: #94a3b8;
  margin-bottom: 0.12rem;
}

.contact-value {
  font-size: 0.88rem;
  line-height: 1.5;
  color: #e2e8f0;
  word-break: break-word;
}

.contact-email {
  overflow-wrap: anywhere;
}

/* Bottom Bar */
.footer-bottom {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.65rem 1rem;
  flex-wrap: wrap;
  padding-top: 1.45rem;
  border-top: 1px solid rgba(255, 255, 255, 0.12);
}

.copyright-text,
.made-with-text {
  font-size: 0.84rem;
  color: #94a3b8;
}

/* Responsive Adjustments */
@media (max-width: 991.98px) {
  .app-footer {
    padding: 3rem 0 1.5rem;
  }

  .footer-about {
    max-width: 520px;
  }
}

@media (max-width: 767.98px) {
  .footer-main {
    padding-bottom: 2rem;
  }

  .contact-card {
    padding: 1.15rem;
  }
}

@media (max-width: 575.98px) {
  .app-footer {
    padding: 2.5rem 0 1.4rem;
  }

  .footer-bottom {
    flex-direction: column;
    align-items: center;
    text-align: center;
    gap: 0.35rem;
  }
}
</style>