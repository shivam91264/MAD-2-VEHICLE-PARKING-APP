<template>
  <div class="users-page-wrapper">
    <Navbar />

    <main class="users-page">
      <!-- PAGE HEADER -->
      <header class="page-header">
        <div class="container">
          <div class="mb-3">
            <router-link to="/admin/dashboard" class="back-link">
              <i class="bi bi-arrow-left" aria-hidden="true"></i>
              <span>Back to Admin Dashboard</span>
            </router-link>
          </div>

          <div class="header-flex">
            <div>
              <span class="eyebrow-badge mb-2">
                <i class="bi bi-people" aria-hidden="true"></i>
                Admin
              </span>
              <h1 class="page-title">Registered Users</h1>
              <p class="page-subtitle mb-0">
                View contact details, addresses, and signup dates for every
                registered account.
              </p>
            </div>

            <div
              v-if="!isLoading && !errorMessage"
              class="header-count-chip"
            >
              <i class="bi bi-person-check" aria-hidden="true"></i>
              <span>
                {{
                  users.length === 1
                    ? '1 User Found'
                    : `${users.length} Users Found`
                }}
              </span>
            </div>
          </div>
        </div>
      </header>

      <!-- MAIN CONTENT -->
      <section class="page-content">
        <div class="container">
          <!-- QUICK SUMMARY STATS (derived from existing users data) -->
          <div
            v-if="!isLoading && !errorMessage && users.length > 0"
            class="row g-3 mb-4"
          >
            <div class="col-6 col-md-4">
              <div class="stat-card">
                <div class="stat-icon icon-blue" aria-hidden="true">
                  <i class="bi bi-people-fill"></i>
                </div>
                <div class="min-w-0">
                  <span class="stat-label">Registered users</span>
                  <span class="stat-value">{{ users.length }}</span>
                </div>
              </div>
            </div>

            <div class="col-6 col-md-4">
              <div class="stat-card">
                <div class="stat-icon icon-green" aria-hidden="true">
                  <i class="bi bi-telephone"></i>
                </div>
                <div class="min-w-0">
                  <span class="stat-label">Phone added</span>
                  <span class="stat-value">
                    {{ users.filter(u => u.phone).length }}
                  </span>
                </div>
              </div>
            </div>

            <div class="col-12 col-md-4">
              <div class="stat-card">
                <div class="stat-icon icon-navy" aria-hidden="true">
                  <i class="bi bi-geo-alt"></i>
                </div>
                <div class="min-w-0">
                  <span class="stat-label">Address added</span>
                  <span class="stat-value">
                    {{ users.filter(u => u.address).length }}
                  </span>
                </div>
              </div>
            </div>
          </div>

          <!-- USERS LIST CARD -->
          <section class="users-list">
            <div class="panel-card">
              <div class="panel-header">
                <div class="d-flex align-items-start gap-3">
                  <div class="section-icon" aria-hidden="true">
                    <i class="bi bi-person-lines-fill"></i>
                  </div>
                  <div>
                    <h2 class="panel-title mb-0">Account Directory</h2>
                    <p class="panel-subtitle mb-0">
                      All registered accounts currently saved in the system.
                    </p>
                  </div>
                </div>

                <span
                  v-if="!isLoading && !errorMessage"
                  class="count-pill"
                >
                  {{ users.length }}
                  {{ users.length === 1 ? 'User' : 'Users' }} Found
                </span>
              </div>

              <!-- LOADING STATE -->
              <div v-if="isLoading" class="state-block text-center">
                <div class="spinner-border state-spinner mb-3" role="status">
                  <span class="visually-hidden">Loading...</span>
                </div>
                <h3 class="state-title">Loading registered users...</h3>
                <p class="state-text mx-auto mb-0">
                  Please wait while we fetch the latest account list.
                </p>
              </div>

              <!-- ERROR STATE -->
              <div v-else-if="errorMessage" class="p-4">
                <div
                  class="alert-banner alert-banner-danger"
                  role="alert"
                >
                  <i
                    class="bi bi-exclamation-triangle-fill"
                    aria-hidden="true"
                  ></i>
                  <div>
                    <strong class="d-block mb-1">Couldn't load users</strong>
                    <span>{{ errorMessage }}</span>
                  </div>
                </div>
              </div>

              <!-- EMPTY STATE -->
              <div v-else-if="users.length === 0" class="state-block text-center">
                <div class="empty-icon mx-auto mb-3" aria-hidden="true">
                  <i class="bi bi-people"></i>
                </div>
                <h3 class="state-title">No users yet</h3>
                <p class="state-text mx-auto mb-0">
                  Registered accounts will appear here once people sign up.
                </p>
              </div>

              <!-- DATA VIEWS -->
              <template v-else>
                <!-- DESKTOP TABLE VIEW -->
                <div class="table-responsive d-none d-lg-block">
                  <table class="table users-table align-middle mb-0">
                    <thead>
                      <tr>
                        <th scope="col" class="ps-4">User ID</th>
                        <th scope="col">Full Name</th>
                        <th scope="col">Email</th>
                        <th scope="col">Phone</th>
                        <th scope="col">Address</th>
                        <th scope="col">Pin Code</th>
                        <th scope="col" class="pe-4">Registered On</th>
                      </tr>
                    </thead>
                    <tbody>
                      <tr v-for="user in users" :key="user.id">
                        <td class="ps-4">
                          <span class="id-badge">#{{ user.id }}</span>
                        </td>

                        <td>
                          <div class="user-identity">
                            <div class="user-avatar" aria-hidden="true">
                              {{
                                user.full_name
                                  ? user.full_name.charAt(0).toUpperCase()
                                  : 'U'
                              }}
                            </div>
                            <span class="user-name">
                              {{ user.full_name }}
                            </span>
                          </div>
                        </td>

                        <td>
                          <span class="user-email">
                            {{ user.email }}
                          </span>
                        </td>

                        <td class="text-nowrap">
                          <span :class="user.phone ? 'cell-text' : 'cell-empty'">
                            {{ user.phone || 'N/A' }}
                          </span>
                        </td>

                        <td>
                          <span
                            class="cell-address"
                            :class="user.address ? 'cell-text' : 'cell-empty'"
                          >
                            {{ user.address || 'N/A' }}
                          </span>
                        </td>

                        <td class="text-nowrap">
                          <span v-if="user.pin_code" class="pincode-badge">
                            {{ user.pin_code }}
                          </span>
                          <span v-else class="cell-empty">N/A</span>
                        </td>

                        <td class="pe-4 text-nowrap">
                          <span class="date-cell">
                            <i class="bi bi-calendar3" aria-hidden="true"></i>
                            <span>{{ formatDate(user.created_at) }}</span>
                          </span>
                        </td>
                      </tr>
                    </tbody>
                  </table>
                </div>

                <!-- TABLET & MOBILE CARD VIEW -->
                <div class="d-lg-none mobile-users-list">
                  <article
                    v-for="user in users"
                    :key="user.id"
                    class="mobile-user-card"
                  >
                    <div class="mobile-card-top">
                      <div class="user-identity min-w-0">
                        <div class="user-avatar" aria-hidden="true">
                          {{
                            user.full_name
                              ? user.full_name.charAt(0).toUpperCase()
                              : 'U'
                          }}
                        </div>
                        <div class="min-w-0">
                          <h3 class="user-name mb-0 text-truncate">
                            {{ user.full_name }}
                          </h3>
                          <span class="mobile-user-email d-block">
                            {{ user.email }}
                          </span>
                        </div>
                      </div>
                      <span class="id-badge flex-shrink-0">#{{ user.id }}</span>
                    </div>

                    <div class="mobile-card-grid">
                      <div class="mobile-meta-item">
                        <span class="mobile-meta-label">
                          <i class="bi bi-telephone" aria-hidden="true"></i>
                          Phone
                        </span>
                        <span
                          class="mobile-meta-value"
                          :class="{ 'cell-empty': !user.phone }"
                        >
                          {{ user.phone || 'N/A' }}
                        </span>
                      </div>

                      <div class="mobile-meta-item">
                        <span class="mobile-meta-label">
                          <i class="bi bi-pin-map" aria-hidden="true"></i>
                          Pin Code
                        </span>
                        <span
                          class="mobile-meta-value"
                          :class="{ 'cell-empty': !user.pin_code }"
                        >
                          {{ user.pin_code || 'N/A' }}
                        </span>
                      </div>

                      <div class="mobile-meta-item mobile-meta-full">
                        <span class="mobile-meta-label">
                          <i class="bi bi-building" aria-hidden="true"></i>
                          Address
                        </span>
                        <span
                          class="mobile-meta-value"
                          :class="{ 'cell-empty': !user.address }"
                        >
                          {{ user.address || 'N/A' }}
                        </span>
                      </div>

                      <div class="mobile-meta-item mobile-meta-full">
                        <span class="mobile-meta-label">
                          <i class="bi bi-calendar3" aria-hidden="true"></i>
                          Registered On
                        </span>
                        <span class="mobile-meta-value">
                          {{ formatDate(user.created_at) }}
                        </span>
                      </div>
                    </div>
                  </article>
                </div>

                <!-- QUIET TABLE FOOTER -->
                <div class="panel-footer">
                  <i class="bi bi-info-circle" aria-hidden="true"></i>
                  <span>
                    Showing all {{ users.length }} registered
                    {{ users.length === 1 ? 'account' : 'accounts' }}.
                  </span>
                </div>
              </template>
            </div>
          </section>
        </div>
      </section>
    </main>

    <Footer />
  </div>
</template>

<script>
import Navbar from '../components/Navbar.vue';
import Footer from '../components/Footer.vue';
import axios from 'axios';
import { API_BASE_URL } from '../api';

export default {
  name: 'ViewUsersPage',
  components: {
    Navbar,
    Footer
  },
  data() {
    return {
      users: [],
      isLoading: false,
      errorMessage: ''
    };
  },
  methods: {
    async fetchUsers() {
      this.isLoading = true;
      this.errorMessage = '';
      try {
        const token = localStorage.getItem('authToken');
        if (!token) {
          this.$router.push('/login');
          return;
        }

        const response = await axios.get(`${API_BASE_URL}/admin/users`, {
          headers: { 'Authorization': `Bearer ${token}` }
        });
        
        this.users = response.data;

      } catch (error) {
        this.errorMessage = 'Failed to load user data. Please ensure you are logged in as an admin.';
        console.error("Error fetching users:", error);
      } finally {
        this.isLoading = false;
      }
    },
    formatDate(isoString) {
        if (!isoString) return 'N/A';
        const options = { year: 'numeric', month: 'long', day: 'numeric' };
        return new Date(isoString).toLocaleDateString(undefined, options);
    }
  },
  created() {
    this.fetchUsers();
  }
};
</script>

<style scoped>
/* Shell & Design Tokens */
.users-page-wrapper {
  --brand-navy: #172554;
  --brand-blue: #2563eb;
  --brand-blue-hover: #1d4ed8;
  --brand-blue-soft: #eff6ff;
  --bg-page: #f8fafc;
  --bg-card: #ffffff;
  --text-primary: #1e293b;
  --text-secondary: #64748b;
  --border-subtle: #e2e8f0;
  --success: #16a34a;
  --success-soft: #f0fdf4;
  --danger: #dc2626;
  --danger-soft: #fef2f2;
  --danger-border: #fecaca;
  --radius-card: 16px;
  --radius-btn: 10px;
  --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.04), 0 4px 14px rgba(15, 23, 42, 0.04);

  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: var(--bg-page);
  overflow-x: clip;
}

.users-page {
  flex: 1;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
    'Helvetica Neue', Arial, sans-serif;
  color: var(--text-primary);
  background-color: var(--bg-page);
}

/* Header Band */
.page-header {
  background-color: var(--bg-card);
  border-bottom: 1px solid var(--border-subtle);
  padding: 1.65rem 0 2.1rem;
}

.back-link {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  font-size: 0.86rem;
  font-weight: 600;
  color: var(--brand-blue);
  text-decoration: none;
  padding: 0.3rem 0.65rem;
  margin-left: -0.65rem;
  border-radius: 8px;
  transition: background-color 0.15s ease, color 0.15s ease;
}

.back-link:hover {
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue-hover);
}

.header-flex {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 1.25rem;
  flex-wrap: wrap;
}

.eyebrow-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--brand-blue);
  background-color: var(--brand-blue-soft);
  padding: 0.3rem 0.75rem;
  border-radius: 999px;
}

.page-title {
  font-size: clamp(1.55rem, 2.6vw, 2rem);
  font-weight: 700;
  line-height: 1.22;
  letter-spacing: -0.02em;
  color: var(--brand-navy);
  margin-bottom: 0.35rem;
}

.page-subtitle {
  font-size: 0.96rem;
  line-height: 1.55;
  color: var(--text-secondary);
  max-width: 560px;
}

.header-count-chip {
  display: inline-flex;
  align-items: center;
  gap: 0.48rem;
  font-size: 0.86rem;
  font-weight: 600;
  color: var(--brand-navy);
  background-color: #f8fafc;
  border: 1px solid var(--border-subtle);
  padding: 0.5rem 0.95rem;
  border-radius: 999px;
  white-space: nowrap;
}

.header-count-chip i {
  color: var(--brand-blue);
}

/* Main Content */
.page-content {
  padding: 2rem 0 4rem;
}

/* Quick Summary Stat Cards */
.stat-card {
  display: flex;
  align-items: center;
  gap: 0.95rem;
  height: 100%;
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: 14px;
  padding: 1.05rem 1.25rem;
  box-shadow: var(--shadow-sm);
}

.stat-icon {
  flex-shrink: 0;
  width: 44px;
  height: 44px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.18rem;
}

.icon-blue {
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
}

.icon-green {
  background-color: var(--success-soft);
  color: var(--success);
}

.icon-navy {
  background-color: #f1f5f9;
  color: var(--brand-navy);
}

.stat-label {
  display: block;
  font-size: 0.8rem;
  font-weight: 500;
  color: var(--text-secondary);
  margin-bottom: 0.12rem;
}

.stat-value {
  display: block;
  font-size: 1.45rem;
  font-weight: 700;
  line-height: 1.15;
  color: var(--brand-navy);
  font-variant-numeric: tabular-nums;
}

/* Panel Card */
.panel-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
}

.panel-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  flex-wrap: wrap;
  padding: 1.35rem 1.6rem;
  border-bottom: 1px solid var(--border-subtle);
  background-color: #ffffff;
}

.section-icon {
  flex-shrink: 0;
  width: 40px;
  height: 40px;
  border-radius: 10px;
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.08rem;
}

.panel-title {
  font-size: 1.08rem;
  font-weight: 700;
  color: var(--brand-navy);
}

.panel-subtitle {
  font-size: 0.85rem;
  color: var(--text-secondary);
  margin-top: 0.14rem;
}

.count-pill {
  display: inline-flex;
  align-items: center;
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--brand-blue);
  background-color: var(--brand-blue-soft);
  border: 1px solid #bfdbfe;
  padding: 0.28rem 0.75rem;
  border-radius: 999px;
  white-space: nowrap;
  font-variant-numeric: tabular-nums;
}

/* Desktop Table */
.users-table {
  min-width: 960px;
  border-collapse: separate;
  border-spacing: 0;
}

.users-table thead th {
  font-size: 0.73rem;
  font-weight: 700;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  color: var(--text-secondary);
  background-color: #f8fafc;
  border-bottom: 1px solid var(--border-subtle);
  padding: 0.9rem 0.85rem;
  white-space: nowrap;
}

.users-table tbody td {
  padding: 1rem 0.85rem;
  border-bottom: 1px solid #f1f5f9;
  font-size: 0.9rem;
  color: var(--text-primary);
  vertical-align: middle;
}

.users-table tbody tr {
  transition: background-color 0.14s ease;
}

.users-table tbody tr:hover {
  background-color: #f8fbff;
}

.users-table tbody tr:last-child td {
  border-bottom: 0;
}

.id-badge {
  display: inline-flex;
  align-items: center;
  font-size: 0.79rem;
  font-weight: 700;
  color: var(--brand-navy);
  background-color: #f1f5f9;
  border: 1px solid #e2e8f0;
  padding: 0.22rem 0.58rem;
  border-radius: 7px;
  font-variant-numeric: tabular-nums;
  white-space: nowrap;
}

.user-identity {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.user-avatar {
  flex-shrink: 0;
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: linear-gradient(135deg, #eff6ff 0%, #dbeafe 100%);
  border: 1px solid #bfdbfe;
  color: var(--brand-blue);
  font-size: 0.88rem;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
  user-select: none;
}

.user-name {
  font-size: 0.92rem;
  font-weight: 600;
  color: var(--brand-navy);
  line-height: 1.3;
}

.user-email {
  font-size: 0.88rem;
  color: #334155;
  white-space: nowrap;
}

.cell-text {
  font-size: 0.88rem;
  color: #334155;
}

.cell-address {
  display: inline-block;
  max-width: 240px;
  line-height: 1.45;
  word-break: break-word;
}

.cell-empty {
  font-size: 0.84rem;
  font-weight: 500;
  color: #94a3b8;
}

.pincode-badge {
  display: inline-flex;
  align-items: center;
  font-size: 0.8rem;
  font-weight: 600;
  color: #334155;
  background-color: #f8fafc;
  border: 1px solid #cbd5e1;
  padding: 0.16rem 0.56rem;
  border-radius: 6px;
  font-variant-numeric: tabular-nums;
}

.date-cell {
  display: inline-flex;
  align-items: center;
  gap: 0.42rem;
  font-size: 0.86rem;
  color: var(--text-secondary);
}

.date-cell i {
  font-size: 0.82rem;
  color: #94a3b8;
}

/* Tablet & Mobile Card List */
.mobile-users-list {
  display: flex;
  flex-direction: column;
  padding: 0.85rem 1rem;
  gap: 0.85rem;
  background-color: #f8fafc;
}

.mobile-user-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: 13px;
  padding: 1.05rem 1.1rem;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
}

.mobile-card-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
  padding-bottom: 0.85rem;
  margin-bottom: 0.85rem;
  border-bottom: 1px solid #f1f5f9;
}

.mobile-user-email {
  font-size: 0.82rem;
  color: var(--text-secondary);
  word-break: break-all;
  margin-top: 0.1rem;
}

.mobile-card-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 0.75rem 1rem;
}

.mobile-meta-item {
  display: flex;
  flex-direction: column;
  gap: 0.18rem;
}

.mobile-meta-full {
  grid-column: 1 / -1;
}

.mobile-meta-label {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: var(--text-secondary);
}

.mobile-meta-label i {
  color: var(--brand-blue);
  font-size: 0.78rem;
}

.mobile-meta-value {
  font-size: 0.88rem;
  font-weight: 500;
  line-height: 1.45;
  color: var(--text-primary);
  word-break: break-word;
}

/* Panel Footer */
.panel-footer {
  display: flex;
  align-items: center;
  gap: 0.45rem;
  padding: 0.9rem 1.6rem;
  background-color: #f8fafc;
  border-top: 1px solid var(--border-subtle);
  font-size: 0.82rem;
  color: var(--text-secondary);
}

.panel-footer i {
  color: var(--brand-blue);
  flex-shrink: 0;
}

/* States */
.state-block {
  padding: 4.25rem 1.5rem;
}

.state-spinner {
  width: 2.25rem;
  height: 2.25rem;
  color: var(--brand-blue);
}

.empty-icon {
  width: 56px;
  height: 56px;
  border-radius: 14px;
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.45rem;
}

.state-title {
  font-size: 1.12rem;
  font-weight: 600;
  color: var(--brand-navy);
  margin-bottom: 0.35rem;
}

.state-text {
  font-size: 0.92rem;
  line-height: 1.55;
  color: var(--text-secondary);
  max-width: 390px;
}

/* Error Banner */
.alert-banner {
  display: flex;
  align-items: flex-start;
  gap: 0.75rem;
  padding: 1rem 1.2rem;
  border-radius: 12px;
  font-size: 0.91rem;
  line-height: 1.5;
  border: 1px solid transparent;
}

.alert-banner-danger {
  background-color: var(--danger-soft);
  border-color: var(--danger-border);
  color: #991b1b;
}

.alert-banner-danger i {
  color: var(--danger);
  font-size: 1.12rem;
  margin-top: 0.12rem;
  flex-shrink: 0;
}

/* Responsive Adjustments */
@media (max-width: 767.98px) {
  .page-content {
    padding: 1.5rem 0 3rem;
  }

  .panel-header {
    padding: 1.15rem 1.25rem;
  }

  .panel-footer {
    padding: 0.85rem 1.25rem;
  }
}

@media (max-width: 575.98px) {
  .page-header {
    padding: 1.35rem 0 1.6rem;
  }

  .stat-card {
    padding: 0.9rem 1rem;
    gap: 0.75rem;
  }

  .stat-icon {
    width: 38px;
    height: 38px;
    font-size: 1.05rem;
  }

  .stat-value {
    font-size: 1.25rem;
  }

  .mobile-users-list {
    padding: 0.75rem;
    gap: 0.75rem;
  }

  .mobile-card-grid {
    grid-template-columns: 1fr;
    gap: 0.65rem;
  }
}
</style>