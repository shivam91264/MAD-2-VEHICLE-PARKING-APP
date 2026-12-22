<template>
  <div class="booking-details-wrapper">
    <Navbar />

    <main class="booking-details-page">
      <!-- PAGE HEADER -->
      <header class="page-header">
        <div class="container">
          <div class="mb-3">
            <router-link to="/user/dashboard" class="back-link">
              <i class="bi bi-arrow-left"></i>
              <span>Back to My Dashboard</span>
            </router-link>
          </div>

          <div v-if="booking" class="header-row">
            <div class="header-main">
              <div class="d-flex align-items-center gap-2 flex-wrap mb-2">
                <span class="booking-id-pill">Booking #{{ booking.id }}</span>
                <span
                  :class="['status-pill', getStatusClass(booking.status)]"
                >
                  {{ booking.status }}
                </span>
              </div>

              <h1 class="page-title">{{ booking.location }}</h1>
              <p class="page-subtitle mb-0">
                <i class="bi bi-geo-alt"></i>
                <span>{{ booking.address }}</span>
              </p>
            </div>
          </div>

          <div v-else>
            <h1 class="page-title mb-1">Booking Details</h1>
            <p class="page-subtitle mb-0">
              View your reservation details, schedule, and parking actions.
            </p>
          </div>
        </div>
      </header>

      <!-- MAIN CONTENT -->
      <section class="page-content">
        <div class="container">
          <div v-if="booking" class="row g-4 align-items-start">
            <!-- LEFT: BOOKING SUMMARY & TIMINGS -->
            <div class="col-lg-8">
              <div class="detail-card">
                <!-- CANCELED BANNER -->
                <div
                  v-if="booking.status === 'canceled'"
                  class="canceled-banner"
                  role="status"
                >
                  <i class="bi bi-x-circle-fill"></i>
                  <div>
                    <strong class="banner-title">This booking was canceled</strong>
                    <p class="banner-text mb-0">
                      This reservation is no longer active. You can head back to
                      your dashboard to book another spot anytime.
                    </p>
                  </div>
                </div>

                <!-- PROGRESS STEPPER (for non-canceled bookings) -->
                <div v-else class="progress-section">
                  <div class="stepper">
                    <div
                      class="step-item"
                      :class="{
                        'is-done':
                          booking.status === 'occupied' ||
                          booking.status === 'Vacated' ||
                          booking.status === 'Completed',
                        'is-active': booking.status === 'Active'
                      }"
                    >
                      <div class="step-circle">
                        <i
                          v-if="
                            booking.status === 'occupied' ||
                            booking.status === 'Vacated' ||
                            booking.status === 'Completed'
                          "
                          class="bi bi-check2"
                        ></i>
                        <span v-else>1</span>
                      </div>
                      <div class="step-meta">
                        <span class="step-label">Booked</span>
                        <span class="step-sub">Spot reserved</span>
                      </div>
                    </div>

                    <div
                      class="step-line"
                      :class="{
                        'is-filled':
                          booking.status === 'occupied' ||
                          booking.status === 'Vacated' ||
                          booking.status === 'Completed'
                      }"
                    ></div>

                    <div
                      class="step-item"
                      :class="{
                        'is-done':
                          booking.status === 'Vacated' ||
                          booking.status === 'Completed',
                        'is-active': booking.status === 'occupied'
                      }"
                    >
                      <div class="step-circle">
                        <i
                          v-if="
                            booking.status === 'Vacated' ||
                            booking.status === 'Completed'
                          "
                          class="bi bi-check2"
                        ></i>
                        <span v-else>2</span>
                      </div>
                      <div class="step-meta">
                        <span class="step-label">Checked In</span>
                        <span class="step-sub">Vehicle parked</span>
                      </div>
                    </div>

                    <div
                      class="step-line"
                      :class="{
                        'is-filled':
                          booking.status === 'Vacated' ||
                          booking.status === 'Completed'
                      }"
                    ></div>

                    <div
                      class="step-item"
                      :class="{
                        'is-done': booking.status === 'Completed',
                        'is-active': booking.status === 'Vacated'
                      }"
                    >
                      <div class="step-circle">
                        <i
                          v-if="booking.status === 'Completed'"
                          class="bi bi-check2"
                        ></i>
                        <span v-else>3</span>
                      </div>
                      <div class="step-meta">
                        <span class="step-label">Completed</span>
                        <span class="step-sub">Checked out</span>
                      </div>
                    </div>
                  </div>
                </div>

                <!-- RESERVATION DETAILS -->
                <div class="card-section">
                  <div class="section-head">
                    <h2 class="section-title mb-0">Reservation Info</h2>
                  </div>

                  <div class="row g-3">
                    <div class="col-sm-6">
                      <div class="info-tile">
                        <div class="info-icon icon-navy">
                          <i class="bi bi-car-front-fill"></i>
                        </div>
                        <div class="info-body">
                          <span class="info-label">Vehicle Number</span>
                          <span class="plate-badge">
                            {{ booking.vehicleNumber }}
                          </span>
                        </div>
                      </div>
                    </div>

                    <div class="col-sm-6">
                      <div class="info-tile">
                        <div class="info-icon icon-blue">
                          <i class="bi bi-hash"></i>
                        </div>
                        <div class="info-body">
                          <span class="info-label">Booking ID</span>
                          <span class="info-value">#{{ booking.id }}</span>
                        </div>
                      </div>
                    </div>

                    <div
                      v-if="
                        booking.rateApplied !== null &&
                        booking.rateApplied !== undefined
                      "
                      class="col-sm-6"
                    >
                      <div class="info-tile">
                        <div class="info-icon icon-blue">
                          <span class="rupee-glyph" aria-hidden="true">₹</span>
                        </div>
                        <div class="info-body">
                          <span class="info-label">Hourly Rate</span>
                          <span class="info-value">
                            ₹{{ booking.rateApplied }}
                            <span class="info-unit">/ hr</span>
                          </span>
                        </div>
                      </div>
                    </div>

                    <div
                      v-if="
                        (booking.status === 'Completed' ||
                          booking.status === 'Vacated') &&
                        booking.totalCost !== null &&
                        booking.totalCost !== undefined
                      "
                      class="col-sm-6"
                    >
                      <div class="info-tile info-tile-highlight">
                        <div class="info-icon icon-success">
                          <i class="bi bi-receipt"></i>
                        </div>
                        <div class="info-body">
                          <span class="info-label">Total Cost</span>
                          <span class="info-value info-value-success">
                            ₹{{ Number(booking.totalCost).toFixed(2) }}
                          </span>
                        </div>
                      </div>
                    </div>
                  </div>
                </div>

                <!-- SCHEDULED TIMES -->
                <div class="card-section">
                  <div class="section-head">
                    <h2 class="section-title mb-0">Scheduled Time</h2>
                  </div>

                  <div class="row g-3">
                    <div class="col-sm-6">
                      <div class="time-tile">
                        <div class="time-tile-header">
                          <i class="bi bi-calendar-event"></i>
                          <span>Start Date &amp; Time</span>
                        </div>
                        <div class="time-date">{{ booking.startDate }}</div>
                        <div class="time-clock">
                          <i class="bi bi-clock"></i>
                          <span>{{ booking.startTime }}</span>
                        </div>
                      </div>
                    </div>

                    <div class="col-sm-6">
                      <div class="time-tile">
                        <div class="time-tile-header">
                          <i class="bi bi-calendar-check"></i>
                          <span>End Date &amp; Time</span>
                        </div>
                        <div class="time-date">{{ booking.endDate }}</div>
                        <div class="time-clock">
                          <i class="bi bi-clock"></i>
                          <span>{{ booking.endTime }}</span>
                        </div>
                      </div>
                    </div>
                  </div>
                </div>

                <!-- ACTUAL CHECK-IN / CHECK-OUT TIMES -->
                <div
                  v-if="booking.checkInTime || booking.checkOutTime"
                  class="card-section border-0"
                >
                  <div class="section-head">
                    <h2 class="section-title mb-0">Visit Log</h2>
                  </div>

                  <div class="row g-3">
                    <div class="col-sm-6" v-if="booking.checkInTime">
                      <div class="time-tile time-tile-log">
                        <div class="time-tile-header log-in">
                          <i class="bi bi-box-arrow-in-right"></i>
                          <span>Check-in Date &amp; Time</span>
                        </div>
                        <div class="time-date">
                          {{ formatDate(booking.checkInTime) }}
                        </div>
                        <div class="time-clock">
                          <i class="bi bi-clock"></i>
                          <span>{{ formatTime(booking.checkInTime) }}</span>
                        </div>
                      </div>
                    </div>

                    <div class="col-sm-6" v-if="booking.checkOutTime">
                      <div class="time-tile time-tile-log">
                        <div class="time-tile-header log-out">
                          <i class="bi bi-box-arrow-right"></i>
                          <span>Check-out Date &amp; Time</span>
                        </div>
                        <div class="time-date">
                          {{ formatDate(booking.checkOutTime) }}
                        </div>
                        <div class="time-clock">
                          <i class="bi bi-clock"></i>
                          <span>{{ formatTime(booking.checkOutTime) }}</span>
                        </div>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </div>

            <!-- RIGHT: ACTIONS & REMINDERS -->
            <div class="col-lg-4">
              <div class="sidebar-sticky">
                <!-- Manage Booking Actions Card -->
                <div class="side-card mb-4">
                  <div class="side-card-head">
                    <h2 class="side-title mb-1">Manage Booking</h2>
                    <p class="side-subtitle mb-0">
                      <span v-if="booking.status === 'Active'">
                        Check in once you arrive, or cancel if your plans
                        change.
                      </span>
                      <span v-else-if="booking.status === 'occupied'">
                        Ready to leave? Release your spot to wrap up and see the
                        final bill.
                      </span>
                      <span v-else-if="booking.status === 'Completed'">
                        This visit is finished. Thanks for parking with us.
                      </span>
                      <span v-else-if="booking.status === 'canceled'">
                        This booking has been canceled, so actions are closed.
                      </span>
                      <span v-else>
                        Available buttons depend on your current booking status.
                      </span>
                    </p>
                  </div>

                  <div class="d-grid gap-2">
                    <button
                      class="btn btn-action-primary"
                      @click="handleAction('checkin')"
                      :disabled="booking.status !== 'Active'"
                    >
                      <i class="bi bi-box-arrow-in-right me-2"></i>
                      Check-in Vehicle
                    </button>

                    <button
                      class="btn btn-action-success"
                      @click="handleAction('releaseAndCheckout')"
                      :disabled="booking.status !== 'occupied'"
                    >
                      <i class="bi bi-box-arrow-right me-2"></i>
                      Release &amp; Pay
                    </button>

                    <div class="action-divider"></div>

                    <button
                      class="btn btn-action-danger"
                      @click="handleAction('cancel')"
                      :disabled="booking.status !== 'Active'"
                    >
                      <i class="bi bi-x-circle me-2"></i>
                      Cancel Booking
                    </button>
                  </div>

                  <div
                    v-if="booking.status === 'Completed'"
                    class="completed-note mt-3"
                  >
                    <i class="bi bi-check-circle-fill"></i>
                    <span>This booking is completed.</span>
                  </div>
                </div>

                <!-- Helpful Reminders Card -->
                <div class="side-card">
                  <div class="d-flex align-items-center gap-2 mb-3">
                    <div class="tip-icon-badge">
                      <i class="bi bi-info-circle-fill"></i>
                    </div>
                    <h3 class="side-small-title mb-0">Good to know</h3>
                  </div>

                  <ul class="reminders-list list-unstyled mb-0">
                    <li>
                      <i class="bi bi-check-circle-fill"></i>
                      <span>
                        Check in after you park so your space stays marked as
                        occupied.
                      </span>
                    </li>
                    <li>
                      <i class="bi bi-check-circle-fill"></i>
                      <span>
                        Use <strong>Release &amp; Pay</strong> when leaving to
                        free the spot and see your total.
                      </span>
                    </li>
                    <li>
                      <i class="bi bi-check-circle-fill"></i>
                      <span>
                        Bookings can only be canceled while they are still
                        active.
                      </span>
                    </li>
                  </ul>
                </div>
              </div>
            </div>
          </div>

          <!-- NOT FOUND / EMPTY STATE -->
          <div v-else class="state-card text-center">
            <div class="empty-icon mx-auto mb-3">
              <i class="bi bi-receipt"></i>
            </div>
            <h2 class="state-title">No booking details to show</h2>
            <p class="state-text mx-auto mb-4">
              This reservation may still be loading, or it could not be found.
              If it does not appear, head back to your dashboard and try again.
            </p>
            <router-link to="/user/dashboard" class="btn btn-back-dashboard">
              <i class="bi bi-arrow-left me-2"></i>
              Back to My Dashboard
            </router-link>
          </div>
        </div>
      </section>
    </main>

    <!-- PAYMENT SUMMARY MODAL -->
    <div
      v-if="showCostModal"
      class="modal fade show d-block custom-modal-backdrop"
      tabindex="-1"
      aria-labelledby="costModalLabel"
      aria-hidden="true"
    >
      <div class="modal-dialog modal-dialog-centered custom-modal-dialog">
        <div class="modal-content custom-modal-content">
          <div class="custom-modal-header">
            <h5 class="custom-modal-title mb-0" id="costModalLabel">
              Payment Summary
            </h5>
            <button
              type="button"
              class="btn-close"
              @click="closeModalAndRedirect"
              aria-label="Close"
            ></button>
          </div>

          <div class="custom-modal-body text-center">
            <div class="success-circle mx-auto mb-3">
              <i class="bi bi-check2"></i>
            </div>

            <p class="modal-lead mb-2">Spot released successfully</p>

            <div class="amount-box mb-3">
              <span class="amount-label">Total payable amount</span>
              <div class="amount-value">₹{{ finalCost.toFixed(2) }}</div>
            </div>

            <div v-if="booking" class="modal-recap text-start mb-3">
              <div class="recap-row">
                <span class="recap-key">Location</span>
                <span class="recap-val">{{ booking.location }}</span>
              </div>
              <div class="recap-row">
                <span class="recap-key">Booking ID</span>
                <span class="recap-val">#{{ booking.id }}</span>
              </div>
              <div class="recap-row mb-0">
                <span class="recap-key">Vehicle</span>
                <span class="recap-val">{{ booking.vehicleNumber }}</span>
              </div>
            </div>

            <p class="modal-thanks mb-0">
              Thanks for using our parking service. Have a safe drive!
            </p>
          </div>

          <div class="custom-modal-footer">
            <button
              type="button"
              class="btn btn-modal-ok w-100"
              @click="closeModalAndRedirect"
            >
              OK
            </button>
          </div>
        </div>
      </div>
    </div>

    <Footer />
  </div>
</template>

<script>
import Navbar from '../components/Navbar.vue';
import Footer from '../components/Footer.vue';
import axios from 'axios';
import { API_BASE_URL } from '../api';

export default {
  name: 'BookingDetailsPage',
  components: {
    Navbar,
    Footer
  },
  data() {
    return {
      booking: null,
      showCostModal: false, 
      finalCost: 0, 
    };
  },
  computed: {
    calculatedDuration() {
      if (!this.booking) return 'N/A';

      let start = new Date(this.booking.startDate + ' ' + this.booking.startTime);
      let end = new Date(this.booking.endDate + ' ' + this.booking.endTime);

      if (this.booking.checkInTime) {
        start = new Date(this.booking.checkInTime);
      }

      if (this.booking.status === 'occupied' && !this.booking.checkOutTime) {
        end = new Date();
      } else if (this.booking.checkOutTime) {
        end = new Date(this.booking.checkOutTime);
      }

      const diffMs = end - start;

      if (this.booking.bookingType === 'hourly') {
        const diffHours = Math.max(0, diffMs / (1000 * 60 * 60));
        return `${diffHours.toFixed(1)} Hours`;
      } else if (this.booking.bookingType === 'daily') {
        const diffDays = Math.max(0, diffMs / (1000 * 60 * 60 * 24));
        return `${Math.ceil(diffDays)} Days`;
      }
      return 'N/A';
    },

    calculatedTotalCost() {
      if (!this.booking || this.booking.status === 'canceled') return 0;

      let start = new Date(this.booking.startDate + ' ' + this.booking.startTime);
      let end = new Date(this.booking.endDate + ' ' + this.booking.endTime);

      if (this.booking.checkInTime) {
        start = new Date(this.booking.checkInTime);
      }

      if (this.booking.status === 'occupied' && !this.booking.checkOutTime) {
        end = new Date();
      } else if (this.booking.checkOutTime) {
        end = new Date(this.booking.checkOutTime);
      }

      const diffMs = end - start;
      const rate = this.booking.rateApplied;

      if (diffMs < 0) return 0;

      if (this.booking.bookingType === 'hourly') {
        const diffHours = diffMs / (1000 * 60 * 60);
        return diffHours * rate;
      } else if (this.booking.bookingType === 'daily') {
        const diffDays = diffMs / (1000 * 60 * 60 * 24);
        return Math.ceil(diffDays) * rate;
      }
      return 0;
    }
  },
  async created() {
    const bookingId = parseInt(this.$route.params.id);
    if (bookingId) {
      await this.fetchBookingDetails(bookingId);
    }
  },
  methods: {
    async fetchBookingDetails(id) {
      try {
        const token = localStorage.getItem('authToken');
        if (!token) {
          console.error('Authentication token not found. Redirecting to login.');
          alert('Authentication error. Please log in again.');
          this.$router.push('/login'); 
          return;
        }

        const response = await axios.get(`${API_BASE_URL}/user/booking-details/${id}`, {
          headers: {
            'Authorization': `Bearer ${token}`
          }
        });
        const apiBooking = response.data[0]; 

        this.booking = {
          id: apiBooking.id,
          location: apiBooking.lot_info.lot_name,
          address: apiBooking.lot_info.address,
          vehicleNumber: apiBooking.vehicle_number,
          startDate: this.formatDate(apiBooking.start_time),
          startTime: this.formatTime(apiBooking.start_time),
          endDate: this.formatDate(apiBooking.end_time),
          endTime: this.formatTime(apiBooking.end_time),
          rateApplied: apiBooking.lot_info.price_per_hour,
          totalCost: apiBooking.total_cost,
          status: apiBooking.status,
          bookingType: apiBooking.booking_type,
          checkInTime: apiBooking.check_in_time || null,
          checkOutTime: apiBooking.check_out_time || null,
        };
      } catch (error) {
        console.error('Error fetching booking details:', error);
        this.booking = null; 
        if (error.response) {
          if (error.response.status === 401) {
            alert('Session expired or unauthorized. Please log in again.');
            this.$router.push('/login');
          } else {
            alert(`Failed to load booking details: ${error.response.data.message || error.message}. Please try again.`);
          }
        } else {
          alert('A network error occurred while fetching booking details. Please check your connection.');
        }
      }
    },

    formatDate(dateTimeString) {
      if (!dateTimeString) return 'N/A';
      try {
        const date = new Date(dateTimeString);
        if (isNaN(date.getTime())) return 'Invalid Date';
        return date.toLocaleDateString('en-CA'); 
      } catch (e) {
        console.error("Error formatting date:", e);
        return 'Error';
      }
    },

    formatTime(dateTimeString) {
      if (!dateTimeString) return 'N/A';
      try {
        const date = new Date(dateTimeString);
        if (isNaN(date.getTime())) return 'Invalid Time';
        return date.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit', hour12: false });
      } catch (e) {
        console.error("Error formatting time:", e);
        return 'Error';
      }
    },

    closeModalAndRedirect() {
      this.showCostModal = false; 
      this.$router.push('/user/dashboard'); 
    },

    async handleAction(actionType) {
      const token = localStorage.getItem('authToken');
      if (!token) {
        console.error('Authentication token not found. Redirecting to login.');
        alert('Authentication error. Please log in again.');
        this.$router.push('/login');
        return;
      }
      const bookingId = this.booking.id;

      try {
        switch (actionType) {
          case 'change':
            if (this.booking.status !== 'Active') {
              alert("You can only change bookings that are 'Active'.");
            } else {
              alert(`'Change Booking' action initiated for Booking ID #${bookingId}.`);
            }
            break;

          case 'cancel':
            if (this.booking.status !== 'Active') {
              alert("You can only cancel 'Active' bookings.");
            } else {
              if (confirm("Are you sure you want to cancel this booking? This action cannot be undone.")) {
                const response = await axios.patch(`${API_BASE_URL}/cancel_booking/${bookingId}`, {}, {
                  headers: { 'Authorization': `Bearer ${token}` }
                });
                if (response.status === 200) {
                  alert("Booking cancelled successfully!");
                  this.booking.status = 'canceled';
                  if (response.data.booking && typeof response.data.booking.total_cost !== 'undefined') {
                     this.booking.totalCost = response.data.booking.total_cost;
                  }
                } else {
                  alert(`Failed to cancel booking. Server responded with status: ${response.status}.`);
                }
              }
            }
            break;

          case 'checkin':
            if (this.booking.status !== 'Active') {
              alert("You can only check in vehicles for 'Active' bookings.");
            } else {
              if (confirm("Are you sure you want to check-in this vehicle?")) {
                const response = await axios.post(`${API_BASE_URL}/user/check_in/${bookingId}`, {}, {
                  headers: { 'Authorization': `Bearer ${token}` }
                });
                if (response.status === 200) {
                  alert("Vehicle checked in successfully! Status updated to 'occupied'.");
                  this.booking.status = 'occupied'; 
                  this.booking.checkInTime = response.data.booking.check_in_time;
                } else {
                  alert(`Failed to check-in vehicle. Server responded with status: ${response.status}.`);
                }
              }
            }
            break;

          case 'releaseAndCheckout':
            if (this.booking.status !== 'occupied') { 
              alert("You can only release and check out vehicles that are currently 'occupied'.");
              return;
            }

            if (confirm("Are you sure you want to check-out this vehicle and finalize payment?")) {
              try {
                console.log(`[Frontend Log] Attempting to call check_out API for booking ID: ${bookingId}`);
                const checkoutResponse = await axios.post(`${API_BASE_URL}/user/check_out/${bookingId}`, {}, {
                  headers: { 'Authorization': `Bearer ${token}` }
                });

                if (checkoutResponse.status === 200) {
                  console.log('[Frontend Log] Check-out successful. Response:', checkoutResponse.data);
                  alert("Vehicle checked out successfully!");
                  
                  if (checkoutResponse.data.booking) {
                      this.booking.status = checkoutResponse.data.booking.status; 
                      this.booking.checkOutTime = checkoutResponse.data.booking.check_out_time;
                  }
                  
                  console.log(`[Frontend Log] Attempting to fetch final cost from _cost API for booking ID: ${bookingId}`);
                  const costResponse = await axios.get(`${API_BASE_URL}/user/_cost/${bookingId}`, {
                    headers: { 'Authorization': `Bearer ${token}` }
                  });

                  if (costResponse.status === 200 && typeof costResponse.data.total_cost !== 'undefined') {
                    console.log('[Frontend Log] Final cost fetched successfully. Response:', costResponse.data);
                    this.finalCost = costResponse.data.total_cost;
                    this.booking.totalCost = this.finalCost; 
                    this.showCostModal = true; 
                  } else {
                    console.error('[Frontend Log] Failed to fetch final cost from _cost API. Response:', costResponse);
                    alert("Vehicle checked out, but we couldn't retrieve the final cost. Please check your dashboard or contact support.");
                  }

                } else {
                  console.error('[Frontend Log] Check-out failed. Response:', checkoutResponse);
                  alert(`Failed to check-out vehicle. Server responded with status: ${checkoutResponse.status}. Please check backend logs.`);
                }
              } catch (error) {
                console.error('[Frontend Log] Error during "Release & Pay" process:', error);
                if (error.response) {
                  if (error.response.status === 401) {
                    alert('Your session has expired or you are unauthorized. Please log in again.');
                    this.$router.push('/login');
                  } else if (error.response.data && error.response.data.message) {
                    alert(`Action failed: ${error.response.data.message}`);
                  } else {
                    alert(`A server error occurred (Status: ${error.response.status}). Please try again.`);
                  }
                } else {
                  alert('A network error occurred. Please check your internet connection and try again.');
                }
              }
            }
            break;
        }
      } catch (error) {
        console.error('[Frontend Log] An unexpected error occurred in handleAction:', error);
      }
    },

    getStatusClass(status) {
      if (status === 'Active') return 'bg-info text-dark';
      if (status === 'occupied') return 'bg-success';
      if (status === 'Vacated') return 'bg-warning text-dark'; 
      if (status === 'Completed') return 'bg-secondary';
      if (status === 'canceled') return 'bg-danger';
      return 'bg-dark'; 
    }
  }
};
</script>

<style scoped>
/* Shell & Design Tokens */
.booking-details-wrapper {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #f8fafc;
}

.booking-details-page {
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
  --success-hover: #15803d;
  --success-soft: #f0fdf4;
  --success-border: #bbf7d0;
  --warning: #b45309;
  --warning-soft: #fffbeb;
  --warning-border: #fde68a;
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

/* Header Band */
.page-header {
  background-color: var(--bg-card);
  border-bottom: 1px solid var(--border-subtle);
  padding: 2rem 0 2.25rem;
}

.back-link {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  font-size: 0.9rem;
  font-weight: 500;
  color: var(--text-secondary);
  text-decoration: none;
  transition: color 0.15s ease;
}

.back-link:hover {
  color: var(--brand-blue);
}

.booking-id-pill {
  display: inline-flex;
  align-items: center;
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--brand-navy);
  background-color: #f1f5f9;
  border: 1px solid var(--border-subtle);
  padding: 0.25rem 0.7rem;
  border-radius: 999px;
}

/* Soft SaaS overrides for getStatusClass() Bootstrap classes */
.status-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.78rem;
  font-weight: 600;
  text-transform: capitalize;
  padding: 0.25rem 0.75rem;
  border-radius: 999px;
  border: 1px solid transparent;
}

.status-pill::before {
  content: '';
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background-color: currentColor;
}

.status-pill.bg-info {
  background-color: var(--brand-blue-soft) !important;
  color: #1d4ed8 !important;
  border-color: #bfdbfe;
}

.status-pill.bg-success {
  background-color: var(--success-soft) !important;
  color: #15803d !important;
  border-color: var(--success-border);
}

.status-pill.bg-warning {
  background-color: var(--warning-soft) !important;
  color: var(--warning) !important;
  border-color: var(--warning-border);
}

.status-pill.bg-secondary {
  background-color: #f1f5f9 !important;
  color: #334155 !important;
  border-color: #cbd5e1;
}

.status-pill.bg-danger {
  background-color: var(--danger-soft) !important;
  color: #b91c1c !important;
  border-color: var(--danger-border);
}

.status-pill.bg-dark {
  background-color: #eef2ff !important;
  color: var(--brand-navy) !important;
  border-color: #c7d2fe;
}

.page-title {
  font-size: clamp(1.5rem, 2.6vw, 2rem);
  font-weight: 700;
  line-height: 1.25;
  letter-spacing: -0.02em;
  color: var(--brand-navy);
  margin-bottom: 0.4rem;
  word-break: break-word;
}

.page-subtitle {
  display: flex;
  align-items: flex-start;
  gap: 0.45rem;
  font-size: 0.95rem;
  line-height: 1.5;
  color: var(--text-secondary);
  word-break: break-word;
}

.page-subtitle i {
  color: var(--brand-blue);
  margin-top: 0.16rem;
  flex-shrink: 0;
}

/* Main Content */
.page-content {
  padding: 2rem 0 4rem;
}

/* Left Detail Card */
.detail-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
}

/* Canceled Banner */
.canceled-banner {
  display: flex;
  align-items: flex-start;
  gap: 0.85rem;
  background-color: var(--danger-soft);
  border-bottom: 1px solid var(--danger-border);
  color: #991b1b;
  padding: 1.15rem 1.75rem;
}

.canceled-banner i {
  font-size: 1.15rem;
  color: var(--danger);
  margin-top: 0.1rem;
  flex-shrink: 0;
}

.banner-title {
  display: block;
  font-size: 0.94rem;
  font-weight: 600;
  margin-bottom: 0.15rem;
}

.banner-text {
  font-size: 0.88rem;
  line-height: 1.45;
}

/* Progress Stepper */
.progress-section {
  padding: 1.5rem 1.75rem;
  background-color: #f8fafc;
  border-bottom: 1px solid var(--border-subtle);
}

.stepper {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
}

.step-item {
  display: flex;
  align-items: center;
  gap: 0.7rem;
  flex-shrink: 0;
}

.step-circle {
  width: 34px;
  height: 34px;
  border-radius: 50%;
  background-color: #e2e8f0;
  color: var(--text-secondary);
  font-size: 0.85rem;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: background-color 0.2s ease, color 0.2s ease;
}

.step-item.is-active .step-circle {
  background-color: var(--brand-blue);
  color: #ffffff;
  box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.16);
}

.step-item.is-done .step-circle {
  background-color: var(--success);
  color: #ffffff;
}

.step-meta {
  display: flex;
  flex-direction: column;
}

.step-label {
  font-size: 0.86rem;
  font-weight: 600;
  color: var(--text-secondary);
  line-height: 1.2;
}

.step-item.is-active .step-label,
.step-item.is-done .step-label {
  color: var(--brand-navy);
}

.step-sub {
  font-size: 0.75rem;
  color: #94a3b8;
  line-height: 1.3;
}

.step-line {
  flex: 1;
  height: 2px;
  min-width: 24px;
  background-color: #cbd5e1;
  border-radius: 999px;
}

.step-line.is-filled {
  background-color: var(--success);
}

/* Inner Sections */
.card-section {
  padding: 1.6rem 1.75rem;
  border-bottom: 1px solid var(--border-subtle);
}

.section-head {
  margin-bottom: 1.1rem;
}

.section-title {
  font-size: 1rem;
  font-weight: 700;
  color: var(--brand-navy);
}

/* Info Tiles */
.info-tile {
  display: flex;
  align-items: center;
  gap: 0.9rem;
  background-color: #f8fafc;
  border: 1px solid var(--border-subtle);
  border-radius: 12px;
  padding: 0.95rem 1.05rem;
  height: 100%;
}

.info-tile-highlight {
  background-color: var(--success-soft);
  border-color: var(--success-border);
}

.info-icon {
  flex-shrink: 0;
  width: 40px;
  height: 40px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.08rem;
}

.icon-navy {
  background-color: #eef2ff;
  color: var(--brand-navy);
}

.icon-blue {
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
}

.icon-success {
  background-color: #dcfce7;
  color: var(--success);
}

.rupee-glyph {
  font-weight: 700;
  font-size: 1.1rem;
  line-height: 1;
}

.info-body {
  display: flex;
  flex-direction: column;
  min-width: 0;
}

.info-label {
  font-size: 0.78rem;
  font-weight: 500;
  color: var(--text-secondary);
  margin-bottom: 0.2rem;
}

.info-value {
  font-size: 1rem;
  font-weight: 700;
  color: var(--brand-navy);
  word-break: break-word;
}

.info-value-success {
  color: #15803d;
}

.info-unit {
  font-size: 0.82rem;
  font-weight: 500;
  color: var(--text-secondary);
}

.plate-badge {
  display: inline-block;
  width: fit-content;
  font-size: 0.92rem;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: var(--brand-navy);
  background-color: #ffffff;
  border: 1.5px solid #cbd5e1;
  border-radius: 7px;
  padding: 0.16rem 0.55rem;
}

/* Time Tiles */
.time-tile {
  background-color: #ffffff;
  border: 1px solid var(--border-subtle);
  border-radius: 12px;
  padding: 1rem 1.15rem;
  height: 100%;
}

.time-tile-log {
  background-color: #f8fafc;
}

.time-tile-header {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--text-secondary);
  text-transform: uppercase;
  letter-spacing: 0.03em;
  margin-bottom: 0.55rem;
}

.time-tile-header i {
  color: var(--brand-blue);
  font-size: 0.9rem;
}

.time-tile-header.log-in i {
  color: var(--brand-blue);
}

.time-tile-header.log-out i {
  color: var(--success);
}

.time-date {
  font-size: 1.05rem;
  font-weight: 700;
  color: var(--brand-navy);
  margin-bottom: 0.2rem;
}

.time-clock {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  font-size: 0.88rem;
  font-weight: 500;
  color: var(--text-secondary);
}

/* Right Sidebar */
.sidebar-sticky {
  position: sticky;
  top: 1.5rem;
}

.side-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 1.45rem;
  box-shadow: var(--shadow-sm);
}

.side-card-head {
  margin-bottom: 1.25rem;
}

.side-title {
  font-size: 1.05rem;
  font-weight: 700;
  color: var(--brand-navy);
}

.side-subtitle {
  font-size: 0.87rem;
  line-height: 1.5;
  color: var(--text-secondary);
}

/* Action Buttons */
.btn-action-primary,
.btn-action-success,
.btn-action-danger {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 44px;
  font-size: 0.92rem;
  font-weight: 600;
  border-radius: var(--radius-btn);
  padding: 0.6rem 1.15rem;
  transition: background-color 0.15s ease, border-color 0.15s ease,
    color 0.15s ease, box-shadow 0.15s ease;
}

.btn-action-primary {
  background-color: var(--brand-blue);
  border: 1px solid var(--brand-blue);
  color: #ffffff;
  box-shadow: 0 2px 6px rgba(37, 99, 235, 0.2);
}

.btn-action-primary:hover:not(:disabled) {
  background-color: var(--brand-blue-hover);
  border-color: var(--brand-blue-hover);
  color: #ffffff;
}

.btn-action-success {
  background-color: var(--success);
  border: 1px solid var(--success);
  color: #ffffff;
  box-shadow: 0 2px 6px rgba(22, 163, 74, 0.2);
}

.btn-action-success:hover:not(:disabled) {
  background-color: var(--success-hover);
  border-color: var(--success-hover);
  color: #ffffff;
}

.btn-action-danger {
  background-color: #ffffff;
  border: 1px solid var(--danger-border);
  color: var(--danger);
}

.btn-action-danger:hover:not(:disabled) {
  background-color: var(--danger-soft);
  border-color: #fca5a5;
  color: #b91c1c;
}

.btn-action-primary:disabled,
.btn-action-success:disabled,
.btn-action-danger:disabled {
  background-color: #f1f5f9;
  border-color: var(--border-subtle);
  color: #94a3b8;
  box-shadow: none;
  cursor: not-allowed;
}

.action-divider {
  height: 1px;
  background-color: var(--border-subtle);
  margin: 0.4rem 0;
}

.completed-note {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.45rem;
  background-color: var(--success-soft);
  border: 1px solid var(--success-border);
  color: #15803d;
  font-size: 0.85rem;
  font-weight: 600;
  padding: 0.65rem 0.9rem;
  border-radius: 10px;
}

/* Reminders Card */
.tip-icon-badge {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.95rem;
}

.side-small-title {
  font-size: 0.95rem;
  font-weight: 600;
  color: var(--brand-navy);
}

.reminders-list {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.reminders-list li {
  display: flex;
  align-items: flex-start;
  gap: 0.6rem;
  font-size: 0.86rem;
  line-height: 1.5;
  color: #475569;
}

.reminders-list i {
  color: var(--success);
  font-size: 0.85rem;
  margin-top: 0.22rem;
  flex-shrink: 0;
}

/* Empty / Not Found State */
.state-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 4.25rem 1.5rem;
  box-shadow: var(--shadow-sm);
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
  font-size: 1.12rem;
  font-weight: 600;
  color: var(--brand-navy);
  margin-bottom: 0.4rem;
}

.state-text {
  font-size: 0.92rem;
  line-height: 1.55;
  color: var(--text-secondary);
  max-width: 420px;
}

.btn-back-dashboard {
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
  text-decoration: none;
  transition: background-color 0.15s ease, border-color 0.15s ease;
}

.btn-back-dashboard:hover {
  background-color: var(--brand-blue-hover);
  border-color: var(--brand-blue-hover);
  color: #ffffff;
}

/* Payment Summary Modal */
.custom-modal-backdrop {
  position: fixed;
  inset: 0;
  width: 100%;
  height: 100%;
  overflow-x: hidden;
  overflow-y: auto;
  background-color: rgba(15, 23, 42, 0.55);
  backdrop-filter: blur(4px);
  z-index: 1050;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 1rem;
}

.custom-modal-dialog {
  position: relative;
  width: 100%;
  max-width: 430px;
  margin: auto;
  pointer-events: none;
}

.custom-modal-content {
  pointer-events: auto;
  background-color: #ffffff;
  border: 1px solid var(--border-subtle);
  border-radius: 20px;
  box-shadow: 0 24px 48px rgba(15, 23, 42, 0.22);
  overflow: hidden;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
    'Helvetica Neue', Arial, sans-serif;
}

.custom-modal-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 1.2rem 1.4rem;
  border-bottom: 1px solid #f1f5f9;
}

.custom-modal-title {
  font-size: 1.05rem;
  font-weight: 700;
  color: var(--brand-navy);
}

.custom-modal-body {
  padding: 1.65rem 1.5rem 1.35rem;
}

.success-circle {
  width: 56px;
  height: 56px;
  border-radius: 50%;
  background-color: var(--success-soft);
  border: 1px solid var(--success-border);
  color: var(--success);
  font-size: 1.85rem;
  display: flex;
  align-items: center;
  justify-content: center;
}

.modal-lead {
  font-size: 0.96rem;
  font-weight: 600;
  color: var(--text-primary);
}

.amount-box {
  background-color: #f8fafc;
  border: 1px solid var(--border-subtle);
  border-radius: 14px;
  padding: 1.1rem 1rem;
}

.amount-label {
  display: block;
  font-size: 0.8rem;
  font-weight: 500;
  color: var(--text-secondary);
  margin-bottom: 0.25rem;
}

.amount-value {
  font-size: clamp(2rem, 6vw, 2.5rem);
  font-weight: 700;
  line-height: 1.1;
  letter-spacing: -0.02em;
  color: var(--success);
}

.modal-recap {
  background-color: #ffffff;
  border: 1px solid var(--border-subtle);
  border-radius: 12px;
  padding: 0.85rem 1rem;
}

.recap-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  font-size: 0.86rem;
  margin-bottom: 0.45rem;
}

.recap-key {
  color: var(--text-secondary);
  flex-shrink: 0;
}

.recap-val {
  color: var(--brand-navy);
  font-weight: 600;
  text-align: right;
  word-break: break-word;
}

.modal-thanks {
  font-size: 0.88rem;
  color: var(--text-secondary);
}

.custom-modal-footer {
  padding: 0.95rem 1.4rem 1.35rem;
}

.btn-modal-ok {
  min-height: 44px;
  font-size: 0.94rem;
  font-weight: 600;
  color: #ffffff;
  background-color: var(--brand-blue);
  border: 1px solid var(--brand-blue);
  border-radius: var(--radius-btn);
  transition: background-color 0.15s ease;
}

.btn-modal-ok:hover {
  background-color: var(--brand-blue-hover);
  border-color: var(--brand-blue-hover);
  color: #ffffff;
}

/* Responsive Adjustments */
@media (max-width: 991.98px) {
  .sidebar-sticky {
    position: static;
  }

  .page-content {
    padding: 1.75rem 0 3rem;
  }
}

@media (max-width: 575.98px) {
  .page-header {
    padding: 1.5rem 0 1.75rem;
  }

  .progress-section,
  .card-section {
    padding: 1.25rem;
  }

  .canceled-banner {
    padding: 1rem 1.25rem;
  }

  .stepper {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.5rem;
  }

  .step-line {
    width: 2px;
    min-width: 0;
    height: 18px;
    margin-left: 16px;
  }
}
</style>