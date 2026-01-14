// Client-side validation for auth forms
function isAlphaOnly(str) {
  return /^[A-Za-z]+$/.test(str);
}

function setupSignupValidation() {
  const username = document.querySelector('input[name="username"]');
  const submit = document.querySelector('.btn-primary');
  const feedback = document.createElement('div');
  feedback.style.fontSize = '13px';
  feedback.style.marginTop = '8px';
  username.parentNode.insertBefore(feedback, username.nextSibling);

  function validate() {
    const val = username.value.trim();
    if (!val) {
      feedback.textContent = '';
      submit.disabled = false;
      submit.style.opacity = '';
      return;
    }
    if (!isAlphaOnly(val)) {
      feedback.textContent = 'Username must contain letters only (A–Z).';
      feedback.style.color = '#b91c1c';
      submit.disabled = true;
      submit.style.opacity = '0.6';
    } else {
      feedback.textContent = '';
      submit.disabled = false;
      submit.style.opacity = '';
    }
  }

  username.addEventListener('input', validate);
  window.addEventListener('load', validate);
}

// Auto-run for signup page
if (document.readyState !== 'loading') {
  if (document.querySelector('.auth-form') && document.querySelector('input[name="confirm"]')) {
    setupSignupValidation();
  }
} else {
  document.addEventListener('DOMContentLoaded', function() {
    if (document.querySelector('.auth-form') && document.querySelector('input[name="confirm"]')) {
      setupSignupValidation();
    }
  });
}