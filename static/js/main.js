/**
 * Student Registration System — main.js
 * Client-side helpers: delete confirmation, alert auto-dismiss,
 * and form validation feedback.
 */

// ---------------------------------------------------------------------------
// Delete confirmation
// ---------------------------------------------------------------------------
function confirmDelete(name) {
  return window.confirm(`Are you sure you want to delete "${name}"? This action cannot be undone.`);
}

// ---------------------------------------------------------------------------
// Auto-dismiss flash alerts after 5 seconds
// ---------------------------------------------------------------------------
(function autoDissmissAlerts() {
  const alerts = document.querySelectorAll('.alert');
  alerts.forEach(function (alert) {
    setTimeout(function () {
      alert.style.transition = 'opacity .4s';
      alert.style.opacity = '0';
      setTimeout(function () { alert.remove(); }, 400);
    }, 5000);
  });
})();

// ---------------------------------------------------------------------------
// Highlight invalid fields on submit (HTML5 constraint validation)
// ---------------------------------------------------------------------------
(function setupFormValidation() {
  const forms = document.querySelectorAll('form[novalidate]');
  forms.forEach(function (form) {
    form.addEventListener('submit', function (e) {
      const invalid = form.querySelectorAll(':invalid');
      if (invalid.length > 0) {
        e.preventDefault();
        invalid.forEach(function (field) {
          field.style.borderColor = '#dc2626';
          field.addEventListener('input', function () {
            field.style.borderColor = '';
          }, { once: true });
        });
        invalid[0].focus();
      }
    });
  });
})();

// ---------------------------------------------------------------------------
// Set today as the default enrollment date on the register page
// ---------------------------------------------------------------------------
(function setDefaultEnrollmentDate() {
  const field = document.getElementById('enrollment_date');
  if (field && !field.value) {
    const today = new Date().toISOString().split('T')[0];
    field.value = today;
  }
})();
