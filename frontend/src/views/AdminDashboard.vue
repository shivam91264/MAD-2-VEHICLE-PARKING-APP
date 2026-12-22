<template>
  <div class="admin-dashboard-wrapper">
    <Navbar />

    <main class="admin-dashboard-page">
      <!-- PAGE HEADER -->
      <header class="page-header">
        <div class="container">
          <div class="header-row">
            <div>
              <span class="role-badge mb-2">
                <i class="bi bi-shield-check"></i>
                Admin Panel
              </span>
              <h1 class="page-title">Admin Dashboard</h1>
              <p class="page-subtitle mb-0">
                Keep track of your parking lots, open spots, and user activity in
                one place.
              </p>
            </div>

            <button
              class="btn btn-add-lot"
              @click="goToManageLotPage(null)"
            >
              <i class="bi bi-plus-lg me-2"></i>
              Add New Lot
            </button>
          </div>
        </div>
      </header>

      <!-- MAIN CONTENT -->
      <section class="dashboard-content">
        <div class="container">
          <!-- KPI STATS GRID -->
          <div class="row g-3 g-md-4 mb-4">
            <div class="col-6 col-lg-3">
              <div class="stat-card h-100">
                <div class="stat-top">
                  <span class="stat-label">Total Lots</span>
                  <div class="stat-icon icon-navy">
                    <i class="bi bi-p-square-fill"></i>
                  </div>
                </div>
                <div class="stat-value">{{ parkingLots.length }}</div>
                <p class="stat-hint mb-0">Active locations</p>
              </div>
            </div>

            <div class="col-6 col-lg-3">
              <div class="stat-card h-100">
                <div class="stat-top">
                  <span class="stat-label">Total Spots</span>
                  <div class="stat-icon icon-blue">
                    <i class="bi bi-grid-3x3-gap-fill"></i>
                  </div>
                </div>
                <div class="stat-value">{{ totalSpots }}</div>
                <p class="stat-hint mb-0">Across all lots</p>
              </div>
            </div>

            <div class="col-6 col-lg-3">
              <div class="stat-card h-100">
                <div class="stat-top">
                  <span class="stat-label">Occupied Spots</span>
                  <div class="stat-icon icon-danger">
                    <i class="bi bi-car-front-fill"></i>
                  </div>
                </div>
                <div class="stat-value">{{ occupiedSpots }}</div>
                <p class="stat-hint mb-0">Currently in use</p>
              </div>
            </div>

            <div class="col-6 col-lg-3">
              <div class="stat-card h-100">
                <div class="stat-top">
                  <span class="stat-label">Total Users</span>
                  <div class="stat-icon icon-success">
                    <i class="bi bi-people-fill"></i>
                  </div>
                </div>
                <div class="stat-value">{{ totalUsers }}</div>
                <p class="stat-hint mb-0">Registered users</p>
              </div>
            </div>
          </div>

          <!-- OVERALL OCCUPANCY STRIP (derived strictly from existing totals) -->
          <div
            v-if="!isLoading && !errorMessage && totalSpots > 0"
            class="occupancy-strip mb-4"
          >
            <div class="occupancy-header">
              <div>
                <span class="occupancy-title">Overall occupancy</span>
                <span class="occupancy-percent">
                  {{
                    Math.min(
                      100,
                      Math.max(0, Math.round((occupiedSpots / totalSpots) * 100))
                    )
                  }}% full
                </span>
              </div>

              <div class="occupancy-legend">
                <span class="legend-item">
                  <span class="legend-dot dot-occupied"></span>
                  {{ occupiedSpots }} occupied
                </span>
                <span class="legend-item">
                  <span class="legend-dot dot-free"></span>
                  {{ Math.max(0, totalSpots - occupiedSpots) }} free
                </span>
              </div>
            </div>

            <div class="occupancy-track">
              <div
                class="occupancy-fill"
                :style="{
                  width:
                    Math.min(
                      100,
                      Math.max(0, Math.round((occupiedSpots / totalSpots) * 100))
                    ) + '%'
                }"
              ></div>
            </div>
          </div>

          <!-- MANAGE PARKING LOTS TABLE CARD -->
          <div class="table-card">
            <div class="table-card-header">
              <div>
                <div class="d-flex align-items-center gap-2 flex-wrap">
                  <h2 class="section-title mb-0">Manage Parking Lots</h2>
                  <span v-if="!isLoading" class="count-pill">
                    {{ parkingLots.length }}
                    {{ parkingLots.length === 1 ? 'lot' : 'lots' }}
                  </span>
                </div>
                <p class="section-subtitle mb-0">
                  Open a lot to check its spaces, edit details, or remove it.
                </p>
              </div>
            </div>

            <!-- LOADING STATE -->
            <div v-if="isLoading" class="state-block text-center">
              <div class="spinner-border state-spinner mb-3" role="status">
                <span class="visually-hidden">Loading...</span>
              </div>
              <h3 class="state-title">Loading parking lots...</h3>
              <p class="state-text mb-0">
                Please wait while we fetch your latest dashboard details.
              </p>
            </div>

            <!-- ERROR STATE -->
            <div v-else-if="errorMessage" class="p-4">
              <div class="alert-banner alert-banner-danger" role="alert">
                <i class="bi bi-exclamation-triangle-fill"></i>
                <div>
                  <strong class="alert-title">Could not complete request</strong>
                  <p class="alert-text mb-0">{{ errorMessage }}</p>
                </div>
              </div>
            </div>

            <!-- EMPTY STATE -->
            <div
              v-else-if="parkingLots.length === 0"
              class="state-block text-center"
            >
              <div class="empty-icon mx-auto mb-3">
                <i class="bi bi-building"></i>
              </div>
              <h3 class="state-title">No parking lots yet</h3>
              <p class="state-text mx-auto mb-4">
                Add your first parking lot so drivers can browse open spots and
                start booking.
              </p>
              <button
                class="btn btn-add-lot"
                @click="goToManageLotPage(null)"
              >
                <i class="bi bi-plus-lg me-2"></i>
                Add New Lot
              </button>
            </div>

            <!-- LOTS TABLE -->
            <div v-else>
              <div class="table-responsive">
                <table class="table lots-table align-middle mb-0">
                  <thead>
                    <tr>
                      <th scope="col">Lot Name</th>
                      <th scope="col">Location</th>
                      <th scope="col">Spots</th>
                      <th scope="col">Price / Hour</th>
                      <th scope="col" class="text-end">Actions</th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr v-for="lot in parkingLots" :key="lot.id">
                      <td>
                        <div class="lot-name-cell">
                          <div class="lot-avatar" aria-hidden="true">P</div>
                          <span class="lot-name-text">{{ lot.name }}</span>
                        </div>
                      </td>

                      <td>
                        <div class="location-cell">
                          <i class="bi bi-geo-alt"></i>
                          <span>{{ lot.address }}</span>
                        </div>
                      </td>

                      <td>
                        <div class="spots-cell">
                          <div class="spots-top-row">
                            <span class="spots-total">
                              {{ lot.total_spots }} total
                            </span>
                            <span
                              v-if="
                                lot.available_spots !== undefined &&
                                lot.available_spots !== null
                              "
                              class="availability-pill"
                              :class="
                                lot.available_spots > 0
                                  ? 'pill-free'
                                  : 'pill-full'
                              "
                            >
                              {{
                                lot.available_spots > 0
                                  ? lot.available_spots + ' free'
                                  : 'Full'
                              }}
                            </span>
                          </div>

                          <div
                            v-if="
                              lot.total_spots > 0 &&
                              lot.available_spots !== undefined &&
                              lot.available_spots !== null
                            "
                            class="mini-track"
                          >
                            <div
                              class="mini-fill"
                              :class="
                                lot.available_spots === 0
                                  ? 'mini-fill-full'
                                  : ''
                              "
                              :style="{
                                width:
                                  Math.min(
                                    100,
                                    Math.max(
                                      0,
                                      Math.round(
                                        ((lot.total_spots -
                                          lot.available_spots) /
                                          lot.total_spots) *
                                          100
                                      )
                                    )
                                  ) + '%'
                              }"
                            ></div>
                          </div>
                        </div>
                      </td>

                      <td>
                        <span class="price-value">₹{{ lot.price }}</span>
                        <span class="price-unit">/ hr</span>
                      </td>

                      <td class="text-end">
                        <div class="action-group">
                          <button
                            class="btn btn-action btn-action-view"
                            @click="viewLotDetails(lot.id)"
                          >
                            <i class="bi bi-eye"></i>
                            <span>View</span>
                          </button>

                          <button
                            class="btn btn-action btn-action-edit"
                            @click="goToManageLotPage(lot.id)"
                          >
                            <i class="bi bi-pencil"></i>
                            <span>Update</span>
                          </button>

                          <button
                            class="btn btn-action btn-action-delete"
                            @click="deleteLot(lot.id)"
                          >
                            <i class="bi bi-trash"></i>
                            <span>Delete</span>
                          </button>
                        </div>
                      </td>
                    </tr>
                  </tbody>
                </table>
              </div>

              <div class="table-card-footer">
                <span>
                  Showing {{ parkingLots.length }} parking
                  {{ parkingLots.length === 1 ? 'lot' : 'lots' }}.
                </span>
              </div>
            </div>
          </div>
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
  name: 'AdminDashboard',
  components: {
    Navbar,
    Footer
  },
  data() {
    return {
      isLoading: false,
      errorMessage: '',
      totalUsers: 0, 
      parkingLots: []
    };
  },
  computed: {
    totalSpots() {
      return this.parkingLots.reduce((total, lot) => total + lot.total_spots, 0);
    },
    occupiedSpots() {
      return this.parkingLots.reduce((total, lot) => total + (lot.total_spots - lot.available_spots), 0);
    }
  },
  methods: {
    async fetchParkingLots() {
      this.isLoading = true;
      this.errorMessage = '';
      try {
        const token = localStorage.getItem('authToken');
        if (!token) {
          this.$router.push('/login');
          return;
        }

        const response = await axios.get(`${API_BASE_URL}/parking_lots`, {
          headers: { 'Authorization': `Bearer ${token}` }
        });
        
        this.parkingLots = response.data;

      } catch (error) {
        this.errorMessage = 'Failed to load parking lots.';
        console.error("Error fetching parking lots:", error);
      } finally {
        this.isLoading = false;
      }
    },

    async fetchTotalUsers() {
      try {
        const token = localStorage.getItem('authToken');
        if (!token) {
          this.$router.push('/login');
          return;
        }

        const response = await axios.get(`${API_BASE_URL}/admin/count_users`, {
          headers: { 'Authorization': `Bearer ${token}` }
        });
        
        this.totalUsers = response.data.count;

      } catch (error) {
        if (error.response && error.response.status === 401) {
          console.error("Unauthorized to fetch user count. Please ensure admin login.");
        } else {
          console.error("Error fetching total users:", error);
        }
        this.totalUsers = 'N/A'; 
      }
    },
    
    goToManageLotPage(lotId) {
      if (lotId) {
        this.$router.push(`/admin/update_lots/${lotId}`);
      } else {
        this.$router.push('/admin/add_lots');
      }
    },
    async deleteLot(lotId) {
      if (!window.confirm("Are you sure you want to delete this parking lot? This action cannot be undone.")) {
        return;
      }

      try {
        const token = localStorage.getItem('authToken');
        await axios.delete(`${API_BASE_URL}/admin/delete_lots/${lotId}`, {
          headers: { 'Authorization': `Bearer ${token}` }
        });
        this.fetchParkingLots();

      } catch (error) {
        this.errorMessage = 'Failed to delete the parking lot.';
        console.error("Error deleting lot:", error);
      }
    },

    viewLotDetails(lotId) {
        this.$router.push(`/admin/lot_details/${lotId}`);
    }
  },
  mounted() {
    this.fetchParkingLots();
    this.fetchTotalUsers(); 
  }
};
</script>

<style scoped>
/* Shell & Design Tokens */
.admin-dashboard-wrapper {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #f8fafc;
}

.admin-dashboard-page {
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
  --success-border: #bbf7d0;
  --danger: #dc2626;
  --danger-soft: #fef2f2;
  --danger-border: #fecaca;
  --radius-card: 16px;
  --radius-btn: 10px;
  --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.04), 0 4px 14px rgba(15, 23, 42, 0.04);

  flex: 1;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
    'Helvetica Neue', Arial, sans-serif;
  color: var(--text-primary);
  background-color: var(--bg-page);
  overflow-x: hidden;
}

/* Page Header */
.page-header {
  background-color: var(--bg-card);
  border-bottom: 1px solid var(--border-subtle);
  padding: 2rem 0 2.25rem;
}

.header-row {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 1.25rem;
  flex-wrap: wrap;
}

.role-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--brand-navy);
  background-color: #eef2ff;
  padding: 0.3rem 0.75rem;
  border-radius: 999px;
}

.page-title {
  font-size: clamp(1.55rem, 2.6vw, 2rem);
  font-weight: 700;
  line-height: 1.25;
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

.btn-add-lot {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 44px;
  padding: 0.6rem 1.35rem;
  font-size: 0.92rem;
  font-weight: 600;
  color: #ffffff;
  background-color: var(--brand-blue);
  border: 1px solid var(--brand-blue);
  border-radius: var(--radius-btn);
  box-shadow: 0 2px 6px rgba(37, 99, 235, 0.22);
  white-space: nowrap;
  transition: background-color 0.15s ease, border-color 0.15s ease,
    box-shadow 0.15s ease, transform 0.15s ease;
}

.btn-add-lot:hover {
  background-color: var(--brand-blue-hover);
  border-color: var(--brand-blue-hover);
  color: #ffffff;
  box-shadow: 0 4px 10px rgba(37, 99, 235, 0.28);
  transform: translateY(-1px);
}

/* Main Content */
.dashboard-content {
  padding: 2rem 0 4rem;
}

/* KPI Stat Cards */
.stat-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 1.35rem 1.4rem;
  box-shadow: var(--shadow-sm);
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.stat-card:hover {
  border-color: #cbd5e1;
  box-shadow: 0 6px 18px rgba(15, 23, 42, 0.06);
}

.stat-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.5rem;
  margin-bottom: 0.9rem;
}

.stat-label {
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--text-secondary);
}

.stat-icon {
  flex-shrink: 0;
  width: 38px;
  height: 38px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.1rem;
}

.icon-navy {
  background-color: #eef2ff;
  color: var(--brand-navy);
}

.icon-blue {
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
}

.icon-danger {
  background-color: var(--danger-soft);
  color: var(--danger);
}

.icon-success {
  background-color: var(--success-soft);
  color: var(--success);
}

.stat-value {
  font-size: clamp(1.55rem, 2.4vw, 2rem);
  font-weight: 700;
  line-height: 1.15;
  letter-spacing: -0.02em;
  color: var(--brand-navy);
  margin-bottom: 0.3rem;
}

.stat-hint {
  font-size: 0.82rem;
  color: var(--text-secondary);
}

/* Overall Occupancy Strip */
.occupancy-strip {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 1.1rem 1.4rem;
  box-shadow: var(--shadow-sm);
}

.occupancy-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
  flex-wrap: wrap;
  margin-bottom: 0.7rem;
}

.occupancy-title {
  font-size: 0.88rem;
  font-weight: 600;
  color: var(--text-primary);
  margin-right: 0.65rem;
}

.occupancy-percent {
  font-size: 0.82rem;
  font-weight: 600;
  color: var(--brand-blue);
  background-color: var(--brand-blue-soft);
  padding: 0.18rem 0.6rem;
  border-radius: 999px;
}

.occupancy-legend {
  display: flex;
  align-items: center;
  gap: 1.1rem;
  flex-wrap: wrap;
}

.legend-item {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.82rem;
  font-weight: 500;
  color: var(--text-secondary);
}

.legend-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
}

.dot-occupied {
  background-color: var(--brand-blue);
}

.dot-free {
  background-color: var(--success);
}

.occupancy-track {
  height: 8px;
  background-color: #dcfce7;
  border-radius: 999px;
  overflow: hidden;
}

.occupancy-fill {
  height: 100%;
  background: linear-gradient(90deg, #172554 0%, #2563eb 100%);
  border-radius: 999px;
  transition: width 0.35s ease;
}

/* Table Card */
.table-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
}

.table-card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding: 1.4rem 1.6rem;
  border-bottom: 1px solid var(--border-subtle);
}

.section-title {
  font-size: 1.12rem;
  font-weight: 700;
  color: var(--brand-navy);
}

.section-subtitle {
  font-size: 0.88rem;
  color: var(--text-secondary);
  margin-top: 0.2rem;
}

.count-pill {
  font-size: 0.76rem;
  font-weight: 600;
  color: var(--brand-navy);
  background-color: #f1f5f9;
  border: 1px solid var(--border-subtle);
  padding: 0.2rem 0.65rem;
  border-radius: 999px;
}

/* States */
.state-block {
  padding: 4rem 1.5rem;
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
  font-size: 1.5rem;
}

.state-title {
  font-size: 1.08rem;
  font-weight: 600;
  color: var(--brand-navy);
  margin-bottom: 0.35rem;
}

.state-text {
  font-size: 0.9rem;
  color: var(--text-secondary);
  max-width: 400px;
}

.alert-banner {
  display: flex;
  align-items: flex-start;
  gap: 0.85rem;
  padding: 1rem 1.25rem;
  border-radius: 12px;
  border: 1px solid transparent;
}

.alert-banner-danger {
  background-color: var(--danger-soft);
  border-color: var(--danger-border);
  color: #991b1b;
}

.alert-banner-danger i {
  font-size: 1.15rem;
  color: var(--danger);
  margin-top: 0.1rem;
  flex-shrink: 0;
}

.alert-title {
  display: block;
  font-size: 0.92rem;
  font-weight: 600;
  margin-bottom: 0.15rem;
}

.alert-text {
  font-size: 0.9rem;
  line-height: 1.45;
}

/* Table Styling */
.lots-table {
  min-width: 780px;
  margin: 0;
}

.lots-table thead th {
  background-color: #f8fafc;
  color: var(--text-secondary);
  font-size: 0.74rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  padding: 0.9rem 1.25rem;
  border-bottom: 1px solid var(--border-subtle);
  white-space: nowrap;
}

.lots-table thead th:first-child,
.lots-table tbody td:first-child {
  padding-left: 1.6rem;
}

.lots-table thead th:last-child,
.lots-table tbody td:last-child {
  padding-right: 1.6rem;
}

.lots-table tbody td {
  padding: 1.05rem 1.25rem;
  border-bottom: 1px solid #f1f5f9;
  color: var(--text-primary);
  font-size: 0.92rem;
}

.lots-table tbody tr {
  transition: background-color 0.12s ease;
}

.lots-table tbody tr:hover {
  background-color: #f8fafc;
}

.lots-table tbody tr:last-child td {
  border-bottom: 0;
}

.lot-name-cell {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.lot-avatar {
  flex-shrink: 0;
  width: 36px;
  height: 36px;
  border-radius: 10px;
  background: linear-gradient(135deg, #172554 0%, #1e3a8a 100%);
  color: #ffffff;
  font-size: 0.92rem;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
}

.lot-name-text {
  font-weight: 600;
  color: var(--brand-navy);
}

.location-cell {
  display: flex;
  align-items: flex-start;
  gap: 0.45rem;
  color: #475569;
  font-size: 0.88rem;
  line-height: 1.45;
  max-width: 260px;
}

.location-cell i {
  color: var(--text-secondary);
  margin-top: 0.16rem;
  flex-shrink: 0;
}

.spots-cell {
  min-width: 140px;
}

.spots-top-row {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  margin-bottom: 0.4rem;
  flex-wrap: wrap;
}

.spots-total {
  font-size: 0.86rem;
  font-weight: 600;
  color: var(--text-primary);
}

.availability-pill {
  font-size: 0.72rem;
  font-weight: 600;
  padding: 0.15rem 0.55rem;
  border-radius: 999px;
  white-space: nowrap;
}

.pill-free {
  background-color: var(--success-soft);
  color: #15803d;
  border: 1px solid var(--success-border);
}

.pill-full {
  background-color: var(--danger-soft);
  color: var(--danger);
  border: 1px solid var(--danger-border);
}

.mini-track {
  height: 5px;
  width: 120px;
  background-color: #e2e8f0;
  border-radius: 999px;
  overflow: hidden;
}

.mini-fill {
  height: 100%;
  background-color: var(--brand-blue);
  border-radius: 999px;
}

.mini-fill-full {
  background-color: var(--danger);
}

.price-value {
  font-size: 0.96rem;
  font-weight: 700;
  color: var(--brand-navy);
}

.price-unit {
  font-size: 0.8rem;
  color: var(--text-secondary);
  margin-left: 0.2rem;
}

/* Action Buttons */
.action-group {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  white-space: nowrap;
}

.btn-action {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  font-size: 0.82rem;
  font-weight: 600;
  padding: 0.4rem 0.78rem;
  border-radius: 8px;
  border: 1px solid transparent;
  transition: background-color 0.15s ease, border-color 0.15s ease,
    color 0.15s ease;
}

.btn-action-view {
  color: #334155;
  background-color: #ffffff;
  border-color: #cbd5e1;
}

.btn-action-view:hover {
  background-color: #f1f5f9;
  color: var(--brand-navy);
  border-color: #94a3b8;
}

.btn-action-edit {
  color: var(--brand-blue);
  background-color: var(--brand-blue-soft);
  border-color: #bfdbfe;
}

.btn-action-edit:hover {
  background-color: var(--brand-blue);
  color: #ffffff;
  border-color: var(--brand-blue);
}

.btn-action-delete {
  color: var(--danger);
  background-color: var(--danger-soft);
  border-color: var(--danger-border);
}

.btn-action-delete:hover {
  background-color: var(--danger);
  color: #ffffff;
  border-color: var(--danger);
}

/* Table Footer */
.table-card-footer {
  padding: 0.9rem 1.6rem;
  background-color: #f8fafc;
  border-top: 1px solid var(--border-subtle);
  font-size: 0.82rem;
  color: var(--text-secondary);
}

/* Responsive Adjustments */
@media (max-width: 767.98px) {
  .page-header {
    padding: 1.5rem 0 1.75rem;
  }

  .header-row {
    flex-direction: column;
    align-items: stretch;
  }

  .btn-add-lot {
    width: 100%;
  }

  .dashboard-content {
    padding: 1.5rem 0 3rem;
  }

  .stat-card {
    padding: 1.1rem 1rem;
  }

  .stat-icon {
    width: 34px;
    height: 34px;
    font-size: 0.98rem;
  }

  .table-card-header {
    padding: 1.2rem 1.25rem;
  }

  .lots-table thead th:first-child,
  .lots-table tbody td:first-child {
    padding-left: 1.25rem;
  }

  .lots-table thead th:last-child,
  .lots-table tbody td:last-child {
    padding-right: 1.25rem;
  }

  .table-card-footer {
    padding: 0.85rem 1.25rem;
  }
}

@media (max-width: 420px) {
  .stat-top {
    margin-bottom: 0.65rem;
  }

  .stat-label {
    font-size: 0.78rem;
  }

  .stat-hint {
    font-size: 0.75rem;
  }
}
</style>