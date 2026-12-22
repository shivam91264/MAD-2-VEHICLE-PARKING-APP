<template>
  <div class="booking-page-wrapper">
    <Navbar />

    <main class="booking-page">
      <!-- PAGE HEADER -->
      <header class="page-header">
        <div class="container">
          <div class="col-xl-11 mx-auto">
            <span class="eyebrow-badge mb-2">
              <i class="bi bi-calendar-check"></i>
              Booking
            </span>
            <h1 class="page-title">Complete Your Booking</h1>
            <p class="page-subtitle mb-0">
              Pick a plan, choose your dates and times, and enter your vehicle
              number to reserve a spot.
            </p>
          </div>
        </div>
      </header>

      <!-- MAIN CONTENT -->
      <section class="page-content">
        <div class="container">
          <div class="col-xl-11 mx-auto">
            <div class="row g-4 align-items-start">
              <!-- RIGHT ON DESKTOP / TOP ON MOBILE: SUMMARY SIDEBAR -->
              <aside class="col-lg-5 order-1 order-lg-2">
                <div class="sidebar-sticky">
                  <div class="summary-card mb-lg-4">
                    <!-- Lot Media Banner with Deep Navy Fallback -->
                    <div class="lot-media-wrap">
                      <div class="lot-img-fallback" aria-hidden="true">
                        <div class="fallback-badge">P</div>
                        <span class="fallback-label">Selected Parking Lot</span>
                      </div>

                      <img
                        v-if="selectedLot.image_url || selectedLot.imageUrl"
                        :src="selectedLot.image_url || selectedLot.imageUrl"
                        class="lot-img"
                        :alt="selectedLot.name || 'Parking lot'"
                        @error="$event.target.style.display = 'none'"
                      />

                      <div class="media-scrim" aria-hidden="true"></div>

                      <span class="banner-pill">Summary</span>

                      <div class="media-caption">
                        <h2 class="media-lot-name mb-1">
                          {{
                            isLoading && !selectedLot.name
                              ? 'Loading lot...'
                              : selectedLot.name || 'Parking Lot'
                          }}
                        </h2>
                        <p
                          v-if="selectedLot.address"
                          class="media-lot-address mb-0"
                        >
                          <i class="bi bi-geo-alt-fill" aria-hidden="true"></i>
                          <span>{{ selectedLot.address }}</span>
                        </p>
                      </div>
                    </div>

                    <!-- Cost Breakdown -->
                    <div class="summary-body">
                      <div class="summary-row">
                        <span class="summary-label">
                          <i class="bi bi-layers" aria-hidden="true"></i>
                          Plan
                        </span>
                        <span class="plan-summary-pill text-capitalize">
                          {{ bookingDetails.type }}
                        </span>
                      </div>

                      <div
                        v-if="
                          bookingDetails.vehicleNumber &&
                          bookingDetails.vehicleNumber.trim()
                        "
                        class="summary-row"
                      >
                        <span class="summary-label">
                          <i class="bi bi-car-front-fill" aria-hidden="true"></i>
                          Vehicle No
                        </span>
                        <span class="plate-badge">
                          {{ bookingDetails.vehicleNumber }}
                        </span>
                      </div>

                      <div class="summary-row">
                        <span class="summary-label">
                          <i class="bi bi-tag" aria-hidden="true"></i>
                          Rate Applied
                        </span>
                        <span class="summary-value">
                          {{ appliedRateText }}
                        </span>
                      </div>

                      <div class="summary-row">
                        <span class="summary-label">
                          <i class="bi bi-clock" aria-hidden="true"></i>
                          Parking Duration
                        </span>
                        <span class="summary-value">
                          {{ parkingDurationText }}
                        </span>
                      </div>

                      <div class="summary-divider"></div>

                      <div class="total-box">
                        <div>
                          <span class="total-label">Total Cost</span>
                          <span class="total-sub d-block">
                            Based on your selected time
                          </span>
                        </div>
                        <span class="total-amount">₹{{ totalCost }}</span>
                      </div>
                    </div>
                  </div>

                  <!-- Helpful Note Card (Desktop only) -->
                  <div class="info-card d-none d-lg-block">
                    <div class="d-flex align-items-center gap-2 mb-3">
                      <div class="info-icon-badge">
                        <i class="bi bi-info-circle"></i>
                      </div>
                      <h3 class="info-card-title mb-0">Good to know</h3>
                    </div>

                    <ul class="info-list list-unstyled mb-0">
                      <li>
                        <i class="bi bi-check-circle-fill"></i>
                        <span>
                          Monthly and permanent bookings of 2 or more days get
                          20% off automatically.
                        </span>
                      </li>
                      <li>
                        <i class="bi bi-check-circle-fill"></i>
                        <span>
                          Your booking confirmation shows up right away and
                          stays saved in your dashboard.
                        </span>
                      </li>
                    </ul>
                  </div>
                </div>
              </aside>

              <!-- LEFT ON DESKTOP / BELOW SUMMARY ON MOBILE: BOOKING FORM -->
              <div class="col-lg-7 order-2 order-lg-1">
                <div class="form-card">
                  <!-- Selected Lot Strip -->
                  <div class="selected-lot-strip">
                    <div class="lot-mini-badge" aria-hidden="true">P</div>
                    <div class="flex-grow-1 min-w-0">
                      <span class="lot-strip-label">Parking Lot</span>
                      <p v-if="isLoading" class="lot-strip-value mb-0">
                        Loading details...
                      </p>
                      <p v-else class="lot-strip-value mb-0">
                        <template v-if="selectedLot.name">
                          {{ selectedLot.name }}
                          <span
                            v-if="selectedLot.address"
                            class="lot-strip-address"
                          >
                            - {{ selectedLot.address }}
                          </span>
                        </template>
                        <template v-else>No parking lot selected</template>
                      </p>
                    </div>
                  </div>

                  <form @submit.prevent="handleBooking">
                    <!-- Section 1: Plan Selector -->
                    <div class="form-section">
                      <div class="section-heading-row">
                        <div class="section-icon">
                          <i class="bi bi-grid"></i>
                        </div>
                        <div>
                          <h2 class="section-title">Choose a Plan</h2>
                          <p class="section-desc mb-0">
                            Pick how you want to use this parking spot.
                          </p>
                        </div>
                      </div>

                      <div
                        class="plan-grid"
                        role="group"
                        aria-label="Booking type"
                      >
                        <div class="plan-item">
                          <input
                            type="radio"
                            class="btn-check"
                            name="bookingType"
                            id="hourly"
                            value="hourly"
                            v-model="bookingDetails.type"
                            autocomplete="off"
                            checked
                          />
                          <label class="plan-card" for="hourly">
                            <span class="plan-card-top">
                              <span class="plan-title">Hourly</span>
                              <span class="plan-radio-dot" aria-hidden="true"></span>
                            </span>
                            <span class="plan-desc">Short single-day visits</span>
                          </label>
                        </div>

                        <div class="plan-item">
                          <input
                            type="radio"
                            class="btn-check"
                            name="bookingType"
                            id="monthly"
                            value="monthly"
                            v-model="bookingDetails.type"
                            autocomplete="off"
                          />
                          <label class="plan-card" for="monthly">
                            <span class="plan-card-top">
                              <span class="plan-title">Monthly</span>
                              <span class="plan-radio-dot" aria-hidden="true"></span>
                            </span>
                            <span class="plan-desc">Daily time slot</span>
                            <span class="plan-discount-tag">20% off 2+ days</span>
                          </label>
                        </div>

                        <div class="plan-item">
                          <input
                            type="radio"
                            class="btn-check"
                            name="bookingType"
                            id="permanent"
                            value="permanent"
                            v-model="bookingDetails.type"
                            autocomplete="off"
                          />
                          <label class="plan-card" for="permanent">
                            <span class="plan-card-top">
                              <span class="plan-title">Permanent</span>
                              <span class="plan-radio-dot" aria-hidden="true"></span>
                            </span>
                            <span class="plan-desc">24/7 reserved stay</span>
                            <span class="plan-discount-tag">20% off 2+ days</span>
                          </label>
                        </div>
                      </div>
                    </div>

                    <!-- Section 2: Dates & Times -->
                    <div class="form-section">
                      <div class="section-heading-row">
                        <div class="section-icon">
                          <i class="bi bi-clock"></i>
                        </div>
                        <div>
                          <h2 class="section-title">Date &amp; Time</h2>
                          <p
                            v-if="bookingDetails.type === 'hourly'"
                            class="section-desc mb-0"
                          >
                            Pick the date and time window for your visit.
                          </p>
                          <p
                            v-else-if="bookingDetails.type === 'monthly'"
                            class="section-desc mb-0"
                          >
                            Select your date range and daily arrival and exit
                            times.
                          </p>
                          <p v-else class="section-desc mb-0">
                            Choose when your 24/7 stay starts and ends.
                          </p>
                        </div>
                      </div>

                      <!-- HOURLY FIELDS -->
                      <div v-if="bookingDetails.type === 'hourly'">
                        <div class="row g-3">
                          <div class="col-md-4">
                            <label
                              for="bookingDate"
                              class="form-label field-label"
                            >
                              Date <span class="required-mark">*</span>
                            </label>
                            <input
                              type="date"
                              class="form-control field-input"
                              id="bookingDate"
                              v-model="bookingDetails.date"
                              :min="getTodayString()"
                              required
                            />
                          </div>
                          <div class="col-6 col-md-4">
                            <label
                              for="startTime"
                              class="form-label field-label"
                            >
                              Start Time <span class="required-mark">*</span>
                            </label>
                            <input
                              type="time"
                              class="form-control field-input"
                              id="startTime"
                              v-model="bookingDetails.startTime"
                              required
                            />
                          </div>
                          <div class="col-6 col-md-4">
                            <label
                              for="endTime"
                              class="form-label field-label"
                            >
                              End Time <span class="required-mark">*</span>
                            </label>
                            <input
                              type="time"
                              class="form-control field-input"
                              id="endTime"
                              v-model="bookingDetails.endTime"
                              required
                            />
                          </div>
                        </div>
                      </div>

                      <!-- MONTHLY FIELDS -->
                      <div v-if="bookingDetails.type === 'monthly'">
                        <div class="row g-3">
                          <div class="col-sm-6">
                            <label
                              for="startDate"
                              class="form-label field-label"
                            >
                              Start Date <span class="required-mark">*</span>
                            </label>
                            <input
                              type="date"
                              class="form-control field-input"
                              id="startDate"
                              v-model="bookingDetails.date"
                              :min="getTodayString()"
                              required
                            />
                          </div>
                          <div class="col-sm-6">
                            <label
                              for="endDate"
                              class="form-label field-label"
                            >
                              End Date <span class="required-mark">*</span>
                            </label>
                            <input
                              type="date"
                              class="form-control field-input"
                              id="endDate"
                              v-model="bookingDetails.endDate"
                              :min="bookingDetails.date"
                              required
                            />
                          </div>
                          <div class="col-6">
                            <label
                              for="dailyStartTime"
                              class="form-label field-label"
                            >
                              Start Time (Daily)
                              <span class="required-mark">*</span>
                            </label>
                            <input
                              type="time"
                              class="form-control field-input"
                              id="dailyStartTime"
                              v-model="bookingDetails.startTime"
                              required
                            />
                          </div>
                          <div class="col-6">
                            <label
                              for="dailyEndTime"
                              class="form-label field-label"
                            >
                              End Time (Daily)
                              <span class="required-mark">*</span>
                            </label>
                            <input
                              type="time"
                              class="form-control field-input"
                              id="dailyEndTime"
                              v-model="bookingDetails.endTime"
                              required
                            />
                          </div>
                        </div>
                      </div>

                      <!-- PERMANENT FIELDS -->
                      <div v-if="bookingDetails.type === 'permanent'">
                        <div class="row g-3">
                          <div class="col-sm-6">
                            <label
                              for="permStartDate"
                              class="form-label field-label"
                            >
                              Start Date <span class="required-mark">*</span>
                            </label>
                            <input
                              type="date"
                              class="form-control field-input"
                              id="permStartDate"
                              v-model="bookingDetails.date"
                              :min="getTodayString()"
                              required
                            />
                          </div>
                          <div class="col-sm-6">
                            <label
                              for="permEndDate"
                              class="form-label field-label"
                            >
                              End Date <span class="required-mark">*</span>
                            </label>
                            <input
                              type="date"
                              class="form-control field-input"
                              id="permEndDate"
                              v-model="bookingDetails.endDate"
                              :min="bookingDetails.date"
                              required
                            />
                          </div>
                        </div>
                      </div>
                    </div>

                    <!-- Section 3: Vehicle Details -->
                    <div class="form-section border-0">
                      <div class="section-heading-row">
                        <div class="section-icon">
                          <i class="bi bi-car-front-fill"></i>
                        </div>
                        <div>
                          <h2 class="section-title">Vehicle Details</h2>
                          <p class="section-desc mb-0">
                            Enter the plate number of the vehicle you'll park.
                          </p>
                        </div>
                      </div>

                      <div>
                        <label
                          for="vehicleNumber"
                          class="form-label field-label"
                        >
                          Vehicle Number <span class="required-mark">*</span>
                        </label>
                        <div class="input-group custom-input-group">
                          <span class="input-group-text" aria-hidden="true">
                            <i class="bi bi-car-front"></i>
                          </span>
                          <input
                            type="text"
                            class="form-control field-input vehicle-input"
                            id="vehicleNumber"
                            placeholder="e.g., MH 12 AB 1234"
                            v-model="bookingDetails.vehicleNumber"
                            required
                          />
                        </div>
                        <p class="field-hint mb-0 mt-2">
                          Match the exact number shown on your license plate.
                        </p>
                      </div>

                      <!-- Error Banner -->
                      <div
                        v-if="errorMessage"
                        class="alert-banner alert-banner-danger mt-4"
                        role="alert"
                      >
                        <i class="bi bi-exclamation-triangle-fill"></i>
                        <span>{{ errorMessage }}</span>
                      </div>
                    </div>

                    <!-- Submit Footer -->
                    <div class="form-actions">
                      <!-- Compact mobile total so users see live updates near the submit button -->
                      <div class="mobile-total-bar d-flex d-lg-none">
                        <div>
                          <span class="mobile-total-label">Total Cost</span>
                          <span class="mobile-total-duration d-block">
                            {{ parkingDurationText }}
                          </span>
                        </div>
                        <span class="mobile-total-value">₹{{ totalCost }}</span>
                      </div>

                      <button
                        type="submit"
                        class="btn btn-primary btn-book w-100"
                        :disabled="!isBookingValid || isLoading"
                      >
                        <template v-if="isLoading">
                          <span
                            class="spinner-border spinner-border-sm me-2"
                            aria-hidden="true"
                          ></span>
                          <span>Booking your spot...</span>
                        </template>
                        <template v-else>
                          <span>Book Now</span>
                          <i
                            class="bi bi-arrow-right ms-2"
                            aria-hidden="true"
                          ></i>
                        </template>
                      </button>

                      <p class="submit-note mb-0">
                        <i class="bi bi-shield-check" aria-hidden="true"></i>
                        <span>
                          Check your dates, times, and vehicle number before
                          confirming.
                        </span>
                      </p>
                    </div>
                  </form>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>
    </main>

    <!-- SUCCESS MODAL -->
    <div class="modal fade" id="bookingSuccessModal" tabindex="-1">
      <div class="modal-dialog modal-dialog-centered custom-modal-dialog">
        <div class="modal-content custom-modal-content">
          <div class="modal-body custom-modal-body text-center position-relative">
            <button
              type="button"
              class="btn-close modal-close-btn"
              data-bs-dismiss="modal"
              aria-label="Close"
            ></button>

            <div class="success-circle mx-auto mb-3">
              <i class="bi bi-check2"></i>
            </div>

            <h3 class="modal-heading mb-2">Booking Successful!</h3>
            <p class="modal-subtext mb-4">
              Your parking spot has been confirmed. You can view the details in
              your dashboard anytime.
            </p>

            <div class="modal-recap text-start mb-4">
              <div v-if="selectedLot.name" class="recap-row">
                <span class="recap-key">Parking Lot</span>
                <span class="recap-val">{{ selectedLot.name }}</span>
              </div>
              <div v-if="bookingDetails.vehicleNumber" class="recap-row">
                <span class="recap-key">Vehicle No</span>
                <span class="recap-val text-uppercase">
                  {{ bookingDetails.vehicleNumber }}
                </span>
              </div>
              <div class="recap-row">
                <span class="recap-key">Duration</span>
                <span class="recap-val">{{ parkingDurationText }}</span>
              </div>
              <div class="recap-divider"></div>
              <div class="recap-row mb-0">
                <span class="recap-key fw-semibold">Total Cost</span>
                <span class="recap-total">₹{{ totalCost }}</span>
              </div>
            </div>

            <button
              type="button"
              class="btn btn-primary btn-book w-100"
              @click="goToDashboard"
            >
              <span>Go to Dashboard</span>
              <i class="bi bi-arrow-right ms-2" aria-hidden="true"></i>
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
import { Modal } from 'bootstrap';

export default {
  name: 'BookingPage',
  components: {
    Navbar,
    Footer
  },
  data() {
    const today = new Date();
    const getTodayString = () => today.toISOString().slice(0, 10);

    return {
      selectedLot: {},
      bookingDetails: {
        type: 'hourly',
        date: getTodayString(), 
        endDate: getTodayString(),
        startTime: '10:00',
        endTime: '12:00',
        vehicleNumber: ''
      },
      isLoading: false,
      errorMessage: '',
      successModal: null,
    };
  },
  created() {
    const lotId = this.$route.params.id;
    if (lotId) {
      this.fetchLotDetails(lotId);
    } else {
        this.errorMessage = "No parking lot selected.";
    }
  },
  mounted() {
    const modalEl = document.getElementById('bookingSuccessModal');
    if (modalEl) {
        this.successModal = new Modal(modalEl);
    }
  },
  computed: {
    bookingCalculation() {
        const type = this.bookingDetails.type;
        const { startTime, endTime, date, endDate } = this.bookingDetails; 

        let startD, endD, startT, endT;

        try {
            startD = new Date(date);
            endD = new Date(endDate);
        } catch (e) {
            return { totalDays: 0, hoursPerDay: 0, appliedRate: 0, totalCost: 0, rateType: 'Invalid Date' };
        }

        try {
            startT = new Date(`1970-01-01T${startTime}`);
            endT = new Date(`1970-01-01T${endTime}`);
        } catch (e) {
            if (type !== 'permanent') {
                return { totalDays: 0, hoursPerDay: 0, appliedRate: 0, totalCost: 0, rateType: 'Invalid Time' };
            }
        }

        let totalDays = 0;
        let hoursPerDay = 0;
        let appliedRate = 0;
        let rateType = 'Standard';

        if (type === 'permanent') {
            if (endD < startD) return { totalDays: 0, hoursPerDay: 0, appliedRate: 0, totalCost: 0, rateType: 'Invalid Dates' };
            totalDays = ((endD - startD) / (1000 * 60 * 60 * 24)) + 1;
            hoursPerDay = 24; 
            appliedRate = (totalDays >= 2) ? (this.selectedLot.price_per_hour || 80) * 0.8 : (this.selectedLot.price_per_hour || 80);
            rateType = (totalDays >= 2) ? 'Permanent (20% Off)' : 'Standard';
        } else { 
            if (type === 'monthly' && endD < startD) return { totalDays: 0, hoursPerDay: 0, appliedRate: 0, totalCost: 0, rateType: 'Invalid Dates' };

            hoursPerDay = (endT.getTime() - startT.getTime()) / (1000 * 60 * 60);
            if (hoursPerDay <= 0) hoursPerDay += 24; 
            if (hoursPerDay <= 0) return { totalDays: 0, hoursPerDay: 0, appliedRate: 0, totalCost: 0, rateType: 'Invalid Time Range' };


            appliedRate = this.selectedLot.price_per_hour || 80;

            if (type === 'hourly') {
                totalDays = 1;
                rateType = 'Standard';
            } else if (type === 'monthly') {
                totalDays = ((endD - startD) / (1000 * 60 * 60 * 24)) + 1;
                appliedRate = (totalDays >= 2) ? (this.selectedLot.price_per_hour || 80) * 0.8 : (this.selectedLot.price_per_hour || 80);
                rateType = (totalDays >= 2) ? 'Monthly (20% Off)' : 'Standard';
            }
        }

        const totalCost = totalDays * hoursPerDay * appliedRate;

        return { totalDays: Math.round(totalDays), hoursPerDay: parseFloat(hoursPerDay.toFixed(1)), appliedRate, totalCost, rateType };
    },
    appliedRateText() {
        const { appliedRate, rateType } = this.bookingCalculation;
        if (!appliedRate) return 'N/A';
        return `₹${appliedRate.toFixed(2)}/hr (${rateType})`;
    },
    parkingDurationText() {
        const { totalDays, hoursPerDay, rateType } = this.bookingCalculation;
        if (totalDays <= 0 && rateType.includes('Invalid')) return 'N/A'; 

        if (this.bookingDetails.type === 'permanent') {
            return `${totalDays} Day${totalDays !== 1 ? 's' : ''} (24/7)`;
        } else if (this.bookingDetails.type === 'hourly') {
            return `${hoursPerDay.toFixed(1)} Hour${hoursPerDay !== 1 ? 's' : ''}`;
        } else if (this.bookingDetails.type === 'monthly') {
            return `${totalDays} Day${totalDays !== 1 ? 's' : ''} (${hoursPerDay.toFixed(1)} hrs/day)`;
        }
        return 'N/A';
    },
    totalCost() {
      const { totalCost } = this.bookingCalculation;
      return totalCost ? totalCost.toFixed(2) : '0.00';
    },
    isBookingValid() {
        const { totalDays, hoursPerDay, rateType } = this.bookingCalculation;
        let durationValid = false;

        if (rateType.includes('Invalid')) return false; 

        if (this.bookingDetails.type === 'permanent') {
            durationValid = totalDays > 0;
        } else {
            durationValid = totalDays > 0 && hoursPerDay > 0;
        }

        return durationValid && this.bookingDetails.vehicleNumber.trim() !== '';
    }
  },
  methods: {
    getTodayString() {
      const today = new Date();
      return today.toISOString().slice(0, 10);
    },
    async fetchLotDetails(lotId) {
        this.isLoading = true;
        try {
            const token = localStorage.getItem('authToken');
            const response = await axios.get(`${API_BASE_URL}/parking_lots`, {
              headers: token ? { 'Authorization': `Bearer ${token}` } : {}
            });
            const lot = response.data.find(l => l.id === parseInt(lotId));
            if (lot) {
                lot.price_per_hour = lot.price_per_hour || lot.price || 80;
                this.selectedLot = lot;
                this.selectedLot.imageUrl = `https://via.placeholder.com/600x400/A7C7E7/FFFFFF?text=${lot.name.replace(/\s/g, '+')}`;
            } else {
                this.errorMessage = "Parking lot not found.";
            }
        } catch (error) {
            console.error("Failed to fetch lot details:", error);
            this.errorMessage = "Could not load parking lot details. Please check your network or server.";
        } finally {
            this.isLoading = false;
        }
    },
    async handleBooking() {
      this.isLoading = true;
      this.errorMessage = "";

      if (!this.selectedLot || !this.selectedLot.id) {
          this.errorMessage = "Could not find parking lot details. Please go back and select a lot again.";
          this.isLoading = false;
          return;
      }

      if (!this.isBookingValid) {
        this.errorMessage = "Please ensure all booking details (dates, times, vehicle number) are valid.";
        this.isLoading = false;
        return;
      }

      const token = localStorage.getItem('authToken');
      if (!token) {
          this.errorMessage = "You must be logged in to make a booking.";
          this.isLoading = false;
          return;
      }

      try {
        const payload = {
          vehicle_number: this.bookingDetails.vehicleNumber,
          booking_type: this.bookingDetails.type,
          start_date: '',
          end_date: '',
          start_time: '',
          end_time: '',
        };

        payload.start_date = this.bookingDetails.date; 

        if (this.bookingDetails.type === 'hourly') {
          payload.start_time = this.bookingDetails.startTime;
          payload.end_time = this.bookingDetails.endTime;
        } else if (this.bookingDetails.type === 'monthly') {
          payload.end_date = this.bookingDetails.endDate;
          payload.start_time = this.bookingDetails.startTime;
          payload.end_time = this.bookingDetails.endTime;
        } else if (this.bookingDetails.type === 'permanent') {
          payload.end_date = this.bookingDetails.endDate;
        }

        const apiUrl = `${API_BASE_URL}/book_slot/${this.selectedLot.id}`;
        const response = await axios.post(apiUrl, payload, {
            headers: {
                'Authorization': `Bearer ${token}`
            }
        });

        if (response.status === 201 || response.status === 200) {
          console.log("Booking successful:", response.data);
          if (this.successModal) {
            this.successModal.show();
          }
        }
      } catch (err) {
        if (err.response && err.response.data) {
            this.errorMessage = err.response.data.msg || "Booking failed. Please try again.";
        } else {
            this.errorMessage = "An unknown error occurred. Make sure your backend server is running and accessible.";
        }
        console.error("Booking failed:", err);
      } finally {
        this.isLoading = false;
      }
    },
    goToDashboard() {
        if (this.successModal) {
            this.successModal.hide();
        }
        this.$router.push('/user/dashboard');
    }
  }
};
</script>

<style scoped>
/* Shell & Design Tokens */
.booking-page-wrapper {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #f8fafc;
}

.booking-page {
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
  --radius-input: 10px;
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
  padding: 2rem 0 2.2rem;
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

/* Main Content */
.page-content {
  padding: 2.25rem 0 4rem;
}

/* Form Card */
.form-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
}

/* Selected Lot Strip */
.selected-lot-strip {
  display: flex;
  align-items: center;
  gap: 0.9rem;
  padding: 1.15rem 1.85rem;
  background-color: #f8fafc;
  border-bottom: 1px solid var(--border-subtle);
}

.lot-mini-badge {
  flex-shrink: 0;
  width: 38px;
  height: 38px;
  border-radius: 10px;
  background: linear-gradient(135deg, #172554 0%, #1e3a8a 100%);
  color: #ffffff;
  font-size: 1.05rem;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
}

.lot-strip-label {
  display: block;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  color: var(--text-secondary);
  margin-bottom: 0.1rem;
}

.lot-strip-value {
  font-size: 0.94rem;
  font-weight: 600;
  color: var(--brand-navy);
  line-height: 1.4;
  word-break: break-word;
}

.lot-strip-address {
  font-weight: 400;
  color: var(--text-secondary);
}

/* Form Sections */
.form-section {
  padding: 1.65rem 1.85rem;
  border-bottom: 1px solid var(--border-subtle);
}

.section-heading-row {
  display: flex;
  align-items: flex-start;
  gap: 0.85rem;
  margin-bottom: 1.25rem;
}

.section-icon {
  flex-shrink: 0;
  width: 38px;
  height: 38px;
  border-radius: 10px;
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.05rem;
}

.section-title {
  font-size: 1.04rem;
  font-weight: 700;
  color: var(--brand-navy);
  margin-bottom: 0.18rem;
}

.section-desc {
  font-size: 0.87rem;
  line-height: 1.45;
  color: var(--text-secondary);
}

/* Plan Selector Grid */
.plan-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 0.75rem;
}

.plan-item {
  display: flex;
}

.plan-card {
  width: 100%;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  padding: 0.95rem 1rem;
  border-radius: 12px;
  background-color: #ffffff;
  border: 1.5px solid var(--border-subtle);
  cursor: pointer;
  transition: border-color 0.15s ease, background-color 0.15s ease,
    box-shadow 0.15s ease;
}

.plan-card:hover {
  border-color: #93c5fd;
  background-color: #f8fbff;
}

.btn-check:checked + .plan-card {
  border-color: var(--brand-blue);
  background-color: var(--brand-blue-soft);
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12);
}

.btn-check:focus-visible + .plan-card {
  outline: none;
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.28);
}

.plan-card-top {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.5rem;
  margin-bottom: 0.25rem;
}

.plan-title {
  font-size: 0.94rem;
  font-weight: 700;
  color: var(--brand-navy);
}

.plan-radio-dot {
  flex-shrink: 0;
  width: 16px;
  height: 16px;
  border-radius: 50%;
  border: 2px solid #cbd5e1;
  background-color: #ffffff;
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.btn-check:checked + .plan-card .plan-radio-dot {
  border-color: var(--brand-blue);
  background-color: var(--brand-blue);
  box-shadow: inset 0 0 0 3px #ffffff;
}

.plan-desc {
  font-size: 0.8rem;
  line-height: 1.4;
  color: var(--text-secondary);
}

.plan-discount-tag {
  margin-top: 0.45rem;
  display: inline-flex;
  align-items: center;
  font-size: 0.7rem;
  font-weight: 600;
  color: #15803d;
  background-color: var(--success-soft);
  border: 1px solid var(--success-border);
  border-radius: 999px;
  padding: 0.14rem 0.5rem;
}

/* Inputs */
.field-label {
  font-size: 0.86rem;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: 0.42rem;
}

.required-mark {
  color: var(--danger);
}

.field-input {
  min-height: 46px;
  font-size: 0.93rem;
  color: var(--text-primary);
  background-color: #ffffff;
  border: 1px solid #cbd5e1;
  border-radius: var(--radius-input);
  padding: 0.55rem 0.85rem;
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.field-input::placeholder {
  color: #94a3b8;
}

.field-input:focus {
  border-color: var(--brand-blue);
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.14);
  outline: none;
}

.custom-input-group > .input-group-text {
  background-color: #f8fafc;
  border: 1px solid #cbd5e1;
  border-right: 0;
  color: var(--text-secondary);
  border-top-left-radius: var(--radius-input);
  border-bottom-left-radius: var(--radius-input);
  border-top-right-radius: 0;
  border-bottom-right-radius: 0;
  padding: 0.5rem 0.85rem;
}

.custom-input-group > .field-input {
  border-top-left-radius: 0;
  border-bottom-left-radius: 0;
  border-top-right-radius: var(--radius-input);
  border-bottom-right-radius: var(--radius-input);
}

.custom-input-group:focus-within > .input-group-text {
  border-color: var(--brand-blue);
  color: var(--brand-blue);
}

.custom-input-group > .field-input:focus {
  position: relative;
  z-index: 2;
}

.vehicle-input {
  font-weight: 600;
  letter-spacing: 0.04em;
}

.vehicle-input::placeholder {
  font-weight: 400;
  letter-spacing: normal;
}

.field-hint {
  font-size: 0.8rem;
  color: var(--text-secondary);
}

/* Error Alert */
.alert-banner {
  display: flex;
  align-items: flex-start;
  gap: 0.65rem;
  padding: 0.85rem 1rem;
  border-radius: 10px;
  font-size: 0.88rem;
  line-height: 1.45;
  border: 1px solid transparent;
}

.alert-banner-danger {
  background-color: var(--danger-soft);
  border-color: var(--danger-border);
  color: #991b1b;
}

.alert-banner-danger i {
  color: var(--danger);
  font-size: 1rem;
  margin-top: 0.12rem;
  flex-shrink: 0;
}

/* Submit Footer */
.form-actions {
  padding: 1.35rem 1.85rem 1.55rem;
  background-color: #f8fafc;
  border-top: 1px solid var(--border-subtle);
}

.mobile-total-bar {
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  background-color: var(--brand-blue-soft);
  border: 1px solid #bfdbfe;
  border-radius: 12px;
  padding: 0.8rem 1rem;
  margin-bottom: 1rem;
}

.mobile-total-label {
  font-size: 0.86rem;
  font-weight: 700;
  color: var(--brand-navy);
}

.mobile-total-duration {
  font-size: 0.76rem;
  color: #475569;
}

.mobile-total-value {
  font-size: 1.3rem;
  font-weight: 700;
  color: var(--brand-blue);
  font-variant-numeric: tabular-nums;
  white-space: nowrap;
}

.btn-book {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 48px;
  padding: 0.65rem 1.5rem;
  font-size: 0.96rem;
  font-weight: 600;
  color: #ffffff;
  background-color: var(--brand-blue);
  border: 1px solid var(--brand-blue);
  border-radius: var(--radius-btn);
  box-shadow: 0 2px 6px rgba(37, 99, 235, 0.22);
  transition: background-color 0.15s ease, border-color 0.15s ease,
    box-shadow 0.15s ease;
}

.btn-book:hover:not(:disabled) {
  background-color: var(--brand-blue-hover);
  border-color: var(--brand-blue-hover);
  color: #ffffff;
  box-shadow: 0 4px 10px rgba(37, 99, 235, 0.28);
}

.btn-book:focus-visible {
  outline: none;
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.28);
}

.btn-book:disabled {
  background-color: #cbd5e1;
  border-color: #cbd5e1;
  color: #475569;
  cursor: not-allowed;
  box-shadow: none;
  opacity: 1;
}

.submit-note {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.42rem;
  margin-top: 0.85rem;
  font-size: 0.8rem;
  color: var(--text-secondary);
  text-align: center;
}

.submit-note i {
  color: var(--brand-blue);
  flex-shrink: 0;
}

/* Sticky Sidebar & Summary Card */
.sidebar-sticky {
  position: sticky;
  top: 1.5rem;
}

.summary-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
}

.lot-media-wrap {
  position: relative;
  width: 100%;
  aspect-ratio: 16 / 9;
  min-height: 195px;
  background:
    radial-gradient(circle at 88% 18%, rgba(37, 99, 235, 0.48), transparent 58%),
    linear-gradient(135deg, #172554 0%, #1e3a8a 100%);
  overflow: hidden;
}

.lot-img-fallback {
  position: absolute;
  inset: 0;
  z-index: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 0.4rem;
  padding-bottom: 2.5rem;
}

.fallback-badge {
  width: 48px;
  height: 48px;
  border-radius: 13px;
  background-color: rgba(255, 255, 255, 0.14);
  border: 1.5px solid rgba(255, 255, 255, 0.28);
  color: #ffffff;
  font-size: 1.45rem;
  font-weight: 800;
  display: flex;
  align-items: center;
  justify-content: center;
}

.fallback-label {
  font-size: 0.76rem;
  font-weight: 500;
  letter-spacing: 0.03em;
  color: #bfdbfe;
}

.lot-img {
  position: absolute;
  inset: 0;
  z-index: 2;
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center;
  display: block;
}

.media-scrim {
  position: absolute;
  inset: 0;
  z-index: 3;
  background: linear-gradient(
    to top,
    rgba(15, 23, 42, 0.88) 0%,
    rgba(15, 23, 42, 0.35) 52%,
    rgba(15, 23, 42, 0.08) 100%
  );
  pointer-events: none;
}

.banner-pill {
  position: absolute;
  top: 0.85rem;
  left: 0.85rem;
  z-index: 4;
  display: inline-flex;
  align-items: center;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  color: #172554;
  background-color: rgba(255, 255, 255, 0.94);
  padding: 0.26rem 0.68rem;
  border-radius: 999px;
}

.media-caption {
  position: absolute;
  left: 1.25rem;
  right: 1.25rem;
  bottom: 1.05rem;
  z-index: 4;
}

.media-lot-name {
  font-size: 1.15rem;
  font-weight: 700;
  line-height: 1.25;
  color: #ffffff;
  word-break: break-word;
}

.media-lot-address {
  display: flex;
  align-items: flex-start;
  gap: 0.38rem;
  font-size: 0.82rem;
  line-height: 1.4;
  color: #dbeafe;
  word-break: break-word;
}

.media-lot-address i {
  margin-top: 0.14rem;
  flex-shrink: 0;
}

.summary-body {
  padding: 1.35rem 1.45rem 1.45rem;
}

.summary-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.85rem;
  padding: 0.62rem 0;
}

.summary-label {
  display: inline-flex;
  align-items: center;
  gap: 0.48rem;
  font-size: 0.87rem;
  color: var(--text-secondary);
  flex-shrink: 0;
}

.summary-label i {
  color: var(--brand-blue);
  font-size: 0.9rem;
}

.summary-value {
  font-size: 0.88rem;
  font-weight: 600;
  color: var(--brand-navy);
  text-align: right;
  word-break: break-word;
}

.plan-summary-pill {
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--brand-blue);
  background-color: var(--brand-blue-soft);
  border: 1px solid #bfdbfe;
  padding: 0.18rem 0.65rem;
  border-radius: 999px;
}

.plate-badge {
  display: inline-block;
  font-size: 0.82rem;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: var(--brand-navy);
  background-color: #f8fafc;
  border: 1.5px solid #cbd5e1;
  border-radius: 7px;
  padding: 0.16rem 0.55rem;
  white-space: nowrap;
}

.summary-divider {
  border-top: 1px dashed #cbd5e1;
  margin: 0.8rem 0 1rem;
}

.total-box {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  background-color: var(--brand-blue-soft);
  border: 1px solid #bfdbfe;
  border-radius: 12px;
  padding: 0.95rem 1.05rem;
}

.total-label {
  font-size: 0.9rem;
  font-weight: 700;
  color: var(--brand-navy);
}

.total-sub {
  font-size: 0.75rem;
  color: #475569;
}

.total-amount {
  font-size: 1.45rem;
  font-weight: 700;
  letter-spacing: -0.02em;
  color: var(--brand-blue);
  font-variant-numeric: tabular-nums;
  white-space: nowrap;
}

/* Info Card */
.info-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 1.3rem 1.45rem;
  box-shadow: var(--shadow-sm);
}

.info-icon-badge {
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

.info-card-title {
  font-size: 0.94rem;
  font-weight: 600;
  color: var(--brand-navy);
}

.info-list {
  display: flex;
  flex-direction: column;
  gap: 0.7rem;
}

.info-list li {
  display: flex;
  align-items: flex-start;
  gap: 0.6rem;
  font-size: 0.84rem;
  line-height: 1.5;
  color: #475569;
}

.info-list i {
  color: var(--success);
  font-size: 0.85rem;
  margin-top: 0.2rem;
  flex-shrink: 0;
}

/* Success Modal (preserves Bootstrap .modal.fade lifecycle) */
.custom-modal-dialog {
  max-width: 430px;
}

.custom-modal-content {
  border: 1px solid #e2e8f0;
  border-radius: 20px;
  box-shadow: 0 24px 48px rgba(15, 23, 42, 0.22);
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
    'Helvetica Neue', Arial, sans-serif;
  overflow: hidden;
}

.custom-modal-body {
  padding: 2.1rem 1.75rem 1.75rem;
}

.modal-close-btn {
  position: absolute;
  top: 1rem;
  right: 1rem;
  opacity: 0.65;
  transition: opacity 0.15s ease;
}

.modal-close-btn:hover {
  opacity: 1;
}

.success-circle {
  width: 64px;
  height: 64px;
  border-radius: 50%;
  background-color: #f0fdf4;
  border: 1px solid #bbf7d0;
  color: #16a34a;
  font-size: 2.15rem;
  display: flex;
  align-items: center;
  justify-content: center;
}

.modal-heading {
  font-size: 1.35rem;
  font-weight: 700;
  color: #172554;
}

.modal-subtext {
  font-size: 0.92rem;
  line-height: 1.55;
  color: #64748b;
}

.modal-recap {
  background-color: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 12px;
  padding: 0.95rem 1.1rem;
}

.recap-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  font-size: 0.87rem;
  margin-bottom: 0.5rem;
}

.recap-key {
  color: #64748b;
}

.recap-val {
  color: #1e293b;
  font-weight: 600;
  text-align: right;
  word-break: break-word;
}

.recap-divider {
  border-top: 1px dashed #cbd5e1;
  margin: 0.65rem 0;
}

.recap-total {
  font-size: 1.08rem;
  font-weight: 700;
  color: #16a34a;
}

/* Modal button standalone styles since modal renders outside .booking-page */
.custom-modal-content .btn-book {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 46px;
  padding: 0.65rem 1.4rem;
  font-size: 0.94rem;
  font-weight: 600;
  color: #ffffff;
  background-color: #2563eb;
  border: 1px solid #2563eb;
  border-radius: 10px;
  box-shadow: 0 2px 6px rgba(37, 99, 235, 0.22);
}

.custom-modal-content .btn-book:hover {
  background-color: #1d4ed8;
  border-color: #1d4ed8;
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

@media (max-width: 767.98px) {
  .plan-grid {
    grid-template-columns: 1fr;
  }

  .plan-card {
    padding: 0.85rem 1rem;
  }
}

@media (max-width: 575.98px) {
  .page-header {
    padding: 1.5rem 0 1.65rem;
  }

  .selected-lot-strip,
  .form-section,
  .form-actions {
    padding-left: 1.25rem;
    padding-right: 1.25rem;
  }

  .summary-body {
    padding: 1.15rem 1.25rem 1.25rem;
  }

  .total-amount {
    font-size: 1.3rem;
  }

  .submit-note {
    align-items: flex-start;
    text-align: left;
  }

  .custom-modal-body {
    padding: 1.85rem 1.25rem 1.4rem;
  }
}
</style>