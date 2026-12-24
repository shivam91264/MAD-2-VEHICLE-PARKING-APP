<template>
  <nav ref="navbar" class="navbar navbar-expand-lg navbar-dark app-navbar">
    <div class="container">
      <!-- Brand Lockup -->
      <router-link
        to="/"
        class="navbar-brand brand-link"
        aria-label="Vehicle Parking App Home"
        @click="closeMenu"
      >
        <div class="brand-logo" aria-hidden="true">P</div>
        <div class="brand-text-group">
          <span class="brand-name">Vehicle Parking</span>
          <span class="brand-sub d-none d-sm-block">
            Parking Management Portal
          </span>
        </div>
      </router-link>

      <!-- Mobile Menu Toggle (Vue-controlled so it always opens & closes cleanly) -->
      <button
        class="navbar-toggler custom-toggler"
        :class="{ 'is-open': isMenuOpen }"
        type="button"
        aria-controls="navItems"
        :aria-expanded="isMenuOpen ? 'true' : 'false'"
        aria-label="Toggle navigation"
        @click="toggleMenu"
      >
        <span class="hamburger-icon" aria-hidden="true">
          <span></span>
          <span></span>
          <span></span>
        </span>
      </button>

      <!-- Collapsible Navigation -->
      <div
        id="navItems"
        class="collapse navbar-collapse custom-collapse"
        :class="{ show: isMenuOpen }"
      >
        <!-- LOGGED-IN MENU -->
        <ul v-if="isLoggedIn" class="navbar-nav ms-auto align-items-lg-center nav-list">
          <li class="nav-item">
            <router-link to="/" class="nav-link custom-nav-link" @click="closeMenu">
              <i class="bi bi-house-door nav-icon d-lg-none" aria-hidden="true"></i>
              <span>Home</span>
            </router-link>
          </li>

          <!-- User Links -->
          <template v-if="userRole === 'user'">
            <li class="nav-item">
              <router-link to="/user/dashboard" class="nav-link custom-nav-link" @click="closeMenu">
                <i class="bi bi-grid-1x2 nav-icon d-lg-none" aria-hidden="true"></i>
                <span>Dashboard</span>
              </router-link>
            </li>
            <li class="nav-item">
              <router-link to="/user/parking" class="nav-link custom-nav-link" @click="closeMenu">
                <i class="bi bi-p-square nav-icon d-lg-none" aria-hidden="true"></i>
                <span>Parkings</span>
              </router-link>
            </li>
            <li class="nav-item">
              <router-link to="/user/search" class="nav-link custom-nav-link" @click="closeMenu">
                <i class="bi bi-search nav-icon d-lg-none" aria-hidden="true"></i>
                <span>Search</span>
              </router-link>
            </li>
            <li class="nav-item">
              <router-link to="/user/summary" class="nav-link custom-nav-link" @click="closeMenu">
                <i class="bi bi-bar-chart-line nav-icon d-lg-none" aria-hidden="true"></i>
                <span>Summary</span>
              </router-link>
            </li>
            <li class="nav-item">
              <router-link to="/user/about" class="nav-link custom-nav-link" @click="closeMenu">
                <i class="bi bi-info-circle nav-icon d-lg-none" aria-hidden="true"></i>
                <span>About</span>
              </router-link>
            </li>
          </template>

          <!-- Admin Links -->
          <template v-else-if="userRole === 'admin'">
            <li class="nav-item">
              <router-link to="/admin/dashboard" class="nav-link custom-nav-link" @click="closeMenu">
                <i class="bi bi-grid-1x2 nav-icon d-lg-none" aria-hidden="true"></i>
                <span>Admin Dashboard</span>
              </router-link>
            </li>
            <li class="nav-item">
              <router-link to="/admin/users" class="nav-link custom-nav-link" @click="closeMenu">
                <i class="bi bi-people nav-icon d-lg-none" aria-hidden="true"></i>
                <span>View Users</span>
              </router-link>
            </li>
            <li class="nav-item">
              <router-link to="/admin/summary" class="nav-link custom-nav-link" @click="closeMenu">
                <i class="bi bi-bar-chart-line nav-icon d-lg-none" aria-hidden="true"></i>
                <span>Admin Summary</span>
              </router-link>
            </li>
            <li class="nav-item d-none d-lg-flex align-items-center ms-lg-1">
              <span class="role-badge">Admin</span>
            </li>
          </template>

          <!-- Divider & Logout Action -->
          <li class="nav-divider d-none d-lg-block" aria-hidden="true"></li>
          <li class="nav-item nav-action-item">
            <div v-if="userRole === 'admin'" class="mobile-role-row d-flex d-lg-none">
              <span class="mobile-role-label">Signed in as</span>
              <span class="role-badge">Admin</span>
            </div>
            <button type="button" class="btn btn-logout" @click="logout">
              <i class="bi bi-box-arrow-right" aria-hidden="true"></i>
              <span>Logout</span>
            </button>
          </li>
        </ul>

        <!-- LOGGED-OUT MENU -->
        <ul v-else class="navbar-nav ms-auto align-items-lg-center nav-list">
          <li class="nav-item">
            <router-link to="/" class="nav-link custom-nav-link" @click="closeMenu">
              <i class="bi bi-house-door nav-icon d-lg-none" aria-hidden="true"></i>
              <span>Home</span>
            </router-link>
          </li>

          <li class="nav-item">
            <router-link to="/user/parking" class="nav-link custom-nav-link" @click="closeMenu">
              <i class="bi bi-p-square nav-icon d-lg-none" aria-hidden="true"></i>
              <span>Parkings</span>
            </router-link>
          </li>

          <li class="nav-item">
            <router-link to="/user/search" class="nav-link custom-nav-link" @click="closeMenu">
              <i class="bi bi-search nav-icon d-lg-none" aria-hidden="true"></i>
              <span>Search</span>
            </router-link>
          </li>

          <li class="nav-item">
            <router-link to="/user/about" class="nav-link custom-nav-link" @click="closeMenu">
              <i class="bi bi-info-circle nav-icon d-lg-none" aria-hidden="true"></i>
              <span>About</span>
            </router-link>
          </li>

          <li class="nav-divider d-none d-lg-block" aria-hidden="true"></li>

          <li class="nav-item nav-auth-actions">
            <router-link to="/login" class="btn btn-nav-login" @click="closeMenu">
              <i class="bi bi-box-arrow-in-right" aria-hidden="true"></i>
              <span>Login</span>
            </router-link>
            <router-link to="/signup" class="btn btn-nav-signup" @click="closeMenu">
              <i class="bi bi-person-plus" aria-hidden="true"></i>
              <span>Signup</span>
            </router-link>
          </li>
        </ul>
      </div>
    </div>
  </nav>
</template>

<script>
export default {
  name: "Navbar",
  data() {
    return {
      isMenuOpen: false
    };
  },
  computed: {
    isLoggedIn() {
      return !!localStorage.getItem('authToken');
    },
    userRole() {
      return localStorage.getItem('userRole');
    }
  },
  watch: {
    $route() {
      this.closeMenu();
    }
  },
  mounted() {
    document.addEventListener('click', this.handleClickOutside);
    document.addEventListener('keydown', this.handleKeydown);
    window.addEventListener('resize', this.handleResize);
  },
  beforeUnmount() {
    document.removeEventListener('click', this.handleClickOutside);
    document.removeEventListener('keydown', this.handleKeydown);
    window.removeEventListener('resize', this.handleResize);
  },
  methods: {
    toggleMenu() {
      this.isMenuOpen = !this.isMenuOpen;
    },
    closeMenu() {
      this.isMenuOpen = false;
    },
    handleClickOutside(event) {
      if (this.isMenuOpen && this.$refs.navbar && !this.$refs.navbar.contains(event.target)) {
        this.closeMenu();
      }
    },
    handleKeydown(event) {
      if (event.key === 'Escape' && this.isMenuOpen) {
        this.closeMenu();
      }
    },
    handleResize() {
      if (window.innerWidth >= 992 && this.isMenuOpen) {
        this.closeMenu();
      }
    },
    logout() {
      console.log("User is logging out...");
      this.closeMenu();
      localStorage.removeItem('authToken');
      localStorage.removeItem('userRole');

      this.$router.push('/login');
    }
  }
};
</script>

<style scoped>
/* Navbar Surface */
.app-navbar {
  position: relative;
  z-index: 1030;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
    'Helvetica Neue', Arial, sans-serif;
  background-color: #0f172a;
  background-image:
    radial-gradient(circle at 92% 0%, rgba(37, 99, 235, 0.22), transparent 42%),
    linear-gradient(90deg, #0f172a 0%, #172554 55%, #0f172a 100%);
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  box-shadow: 0 4px 20px rgba(15, 23, 42, 0.14);
  padding: 0.78rem 0;
}

/* Brand Lockup */
.brand-link {
  display: inline-flex;
  align-items: center;
  gap: 0.75rem;
  padding: 0.15rem 0;
  margin-right: 1rem;
  text-decoration: none;
  border-radius: 10px;
  transition: opacity 0.15s ease;
}

.brand-link:hover {
  opacity: 0.92;
}

.brand-link:focus-visible {
  outline: 2px solid #93c5fd;
  outline-offset: 4px;
}

.brand-logo {
  flex-shrink: 0;
  width: 38px;
  height: 38px;
  border-radius: 10px;
  background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
  border: 1px solid rgba(255, 255, 255, 0.22);
  color: #ffffff;
  font-size: 1.15rem;
  font-weight: 800;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 2px 8px rgba(37, 99, 235, 0.32);
}

.brand-text-group {
  display: flex;
  flex-direction: column;
  line-height: 1.15;
}

.brand-name {
  font-size: 1.02rem;
  font-weight: 700;
  letter-spacing: -0.015em;
  color: #ffffff;
  white-space: nowrap;
}

.brand-sub {
  font-size: 0.7rem;
  font-weight: 500;
  color: #bfdbfe;
  margin-top: 0.12rem;
  white-space: nowrap;
}

/* Mobile Toggler */
.custom-toggler {
  position: relative;
  z-index: 1031;
  min-width: 40px;
  min-height: 38px;
  padding: 0.42rem 0.58rem;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 9px;
  background-color: rgba(255, 255, 255, 0.06);
  transition: background-color 0.15s ease, border-color 0.15s ease;
}

.custom-toggler:hover,
.custom-toggler.is-open {
  background-color: rgba(255, 255, 255, 0.12);
  border-color: rgba(255, 255, 255, 0.32);
}

.custom-toggler:focus {
  box-shadow: none;
  outline: none;
}

.custom-toggler:focus-visible {
  box-shadow: 0 0 0 3px rgba(147, 197, 253, 0.35);
  outline: none;
}

/* Animated Hamburger / Close Icon */
.hamburger-icon {
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 5px;
  width: 20px;
  height: 20px;
}

.hamburger-icon span {
  display: block;
  width: 100%;
  height: 2px;
  background-color: #e2e8f0;
  border-radius: 2px;
  transition: transform 0.2s ease, opacity 0.2s ease;
}

.custom-toggler.is-open .hamburger-icon span:nth-child(1) {
  transform: translateY(7px) rotate(45deg);
}

.custom-toggler.is-open .hamburger-icon span:nth-child(2) {
  opacity: 0;
}

.custom-toggler.is-open .hamburger-icon span:nth-child(3) {
  transform: translateY(-7px) rotate(-45deg);
}

/* Nav Links */
.nav-list {
  gap: 0.2rem;
}

.custom-nav-link {
  display: inline-flex;
  align-items: center;
  gap: 0.55rem;
  padding: 0.46rem 0.78rem !important;
  font-size: 0.9rem;
  font-weight: 500;
  color: #cbd5e1 !important;
  border-radius: 9px;
  border: 1px solid transparent;
  white-space: nowrap;
  transition: color 0.15s ease, background-color 0.15s ease,
    border-color 0.15s ease;
}

.custom-nav-link:hover {
  color: #ffffff !important;
  background-color: rgba(255, 255, 255, 0.08);
}

.custom-nav-link:focus-visible {
  outline: none;
  box-shadow: 0 0 0 3px rgba(147, 197, 253, 0.32);
}

.custom-nav-link.router-link-exact-active {
  color: #ffffff !important;
  font-weight: 600;
  background-color: rgba(37, 99, 235, 0.28);
  border-color: rgba(147, 197, 253, 0.32);
}

.nav-icon {
  font-size: 0.96rem;
  color: #93c5fd;
  width: 1.15rem;
  text-align: center;
  flex-shrink: 0;
}

/* Admin Role Pill */
.role-badge {
  display: inline-flex;
  align-items: center;
  font-size: 0.7rem;
  font-weight: 700;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  color: #fde68a;
  background-color: rgba(245, 158, 11, 0.16);
  border: 1px solid rgba(253, 230, 138, 0.32);
  padding: 0.22rem 0.6rem;
  border-radius: 999px;
  white-space: nowrap;
}

/* Subtle Desktop Divider */
.nav-divider {
  width: 1px;
  height: 24px;
  background-color: rgba(255, 255, 255, 0.14);
  margin: 0 0.65rem;
}

/* Action Buttons */
.nav-action-item {
  display: flex;
  align-items: center;
}

.nav-auth-actions {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.btn-logout {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.42rem;
  min-height: 38px;
  padding: 0.42rem 0.98rem;
  font-size: 0.87rem;
  font-weight: 600;
  color: #fecaca;
  background-color: rgba(239, 68, 68, 0.14);
  border: 1px solid rgba(248, 113, 113, 0.38);
  border-radius: 9px;
  white-space: nowrap;
  transition: background-color 0.15s ease, border-color 0.15s ease,
    color 0.15s ease;
}

.btn-logout:hover {
  background-color: #dc2626;
  border-color: #dc2626;
  color: #ffffff;
}

.btn-logout:focus-visible {
  outline: none;
  box-shadow: 0 0 0 3px rgba(248, 113, 113, 0.35);
}

.btn-nav-login {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.42rem;
  min-height: 38px;
  padding: 0.42rem 0.98rem;
  font-size: 0.88rem;
  font-weight: 600;
  color: #e2e8f0;
  background-color: rgba(255, 255, 255, 0.06);
  border: 1px solid rgba(255, 255, 255, 0.22);
  border-radius: 9px;
  text-decoration: none;
  white-space: nowrap;
  transition: background-color 0.15s ease, border-color 0.15s ease,
    color 0.15s ease;
}

.btn-nav-login:hover,
.btn-nav-login.router-link-exact-active {
  background-color: rgba(255, 255, 255, 0.14);
  border-color: rgba(255, 255, 255, 0.38);
  color: #ffffff;
}

.btn-nav-signup {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.42rem;
  min-height: 38px;
  padding: 0.42rem 1.05rem;
  font-size: 0.88rem;
  font-weight: 600;
  color: #ffffff;
  background-color: #2563eb;
  border: 1px solid #2563eb;
  border-radius: 9px;
  text-decoration: none;
  white-space: nowrap;
  box-shadow: 0 2px 8px rgba(37, 99, 235, 0.3);
  transition: background-color 0.15s ease, border-color 0.15s ease,
    box-shadow 0.15s ease;
}

.btn-nav-signup:hover,
.btn-nav-signup.router-link-exact-active {
  background-color: #1d4ed8;
  border-color: #1d4ed8;
  color: #ffffff;
  box-shadow: 0 4px 12px rgba(37, 99, 235, 0.38);
}

.btn-nav-login:focus-visible,
.btn-nav-signup:focus-visible {
  outline: none;
  box-shadow: 0 0 0 3px rgba(147, 197, 253, 0.38);
}

/* Mobile & Tablet Dropdown */
@media (max-width: 991.98px) {
  .app-navbar {
    padding: 0.68rem 0;
  }

  .custom-collapse {
    position: absolute;
    top: 100%;
    left: 0;
    right: 0;
    z-index: 1030;
    max-height: calc(100vh - 68px);
    overflow-y: auto;
    background: linear-gradient(180deg, #132048 0%, #0f172a 100%);
    padding: 0.85rem 1rem 1.15rem;
    border-top: 1px solid rgba(255, 255, 255, 0.1);
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    border-bottom-left-radius: 16px;
    border-bottom-right-radius: 16px;
    box-shadow: 0 20px 36px rgba(15, 23, 42, 0.34);
  }

  .custom-collapse.show {
    animation: mobileMenuIn 0.18s ease-out;
  }

  @keyframes mobileMenuIn {
    from {
      opacity: 0;
      transform: translateY(-6px);
    }
    to {
      opacity: 1;
      transform: translateY(0);
    }
  }

  .nav-list {
    gap: 0.28rem;
  }

  .custom-nav-link {
    width: 100%;
    min-height: 44px;
    padding: 0.6rem 0.85rem !important;
    font-size: 0.94rem;
  }

  .nav-action-item {
    flex-direction: column;
    align-items: stretch;
    gap: 0.65rem;
    margin-top: 0.55rem;
    padding-top: 0.85rem;
    border-top: 1px solid rgba(255, 255, 255, 0.1);
  }

  .mobile-role-row {
    align-items: center;
    justify-content: space-between;
    padding: 0 0.25rem;
  }

  .mobile-role-label {
    font-size: 0.8rem;
    color: #94a3b8;
  }

  .btn-logout {
    width: 100%;
    min-height: 44px;
    font-size: 0.92rem;
  }

  .nav-auth-actions {
    flex-direction: column;
    align-items: stretch;
    gap: 0.55rem;
    margin-top: 0.55rem;
    padding-top: 0.85rem;
    border-top: 1px solid rgba(255, 255, 255, 0.1);
  }

  .btn-nav-login,
  .btn-nav-signup {
    width: 100%;
    min-height: 44px;
    font-size: 0.92rem;
  }
}

@media (max-width: 359.98px) {
  .brand-logo {
    width: 34px;
    height: 34px;
    font-size: 1.05rem;
  }

  .brand-name {
    font-size: 0.95rem;
  }
}
</style>
