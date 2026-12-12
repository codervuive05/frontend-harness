const filters = [...document.querySelectorAll('.filter button')];
const cards = [...document.querySelectorAll('.class-card')];
filters.forEach(button => button.addEventListener('click', () => {
  filters.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
  cards.forEach(card => { card.hidden = button.dataset.age !== 'all' && card.dataset.group !== button.dataset.age; });
  document.querySelector('#count').textContent = `${cards.filter(card => !card.hidden).length} lớp minh họa${button.dataset.age === 'all' ? ' dành cho bé' : ` cho bé ${button.textContent}`}`;
}));
const form = document.querySelector('#interest-form');
const age = document.querySelector('#child-age');
const chosen = document.querySelector('#chosen-class');
const success = document.querySelector('#success');
function compatibleClasses() {
  [...chosen.options].forEach(option => { option.disabled = Boolean(option.value && age.value && option.dataset.age !== age.value); });
  if (chosen.selectedOptions[0]?.disabled) chosen.value = '';
}
age.addEventListener('change', compatibleClasses);
document.querySelectorAll('.class-select').forEach(button => button.addEventListener('click', () => {
  age.value = button.dataset.age;
  compatibleClasses();
  chosen.value = button.dataset.class;
  success.hidden = true;
  document.querySelector('#interest').scrollIntoView({behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth'});
  document.querySelector('#parent').focus({preventScroll:true});
  clearErrors();
}));
const fields = [[form.elements.parent, 'parent-error'], [form.elements.email, 'email-error'], [age, 'age-error'], [chosen, 'class-error']];
function clearErrors() { fields.forEach(([field, id]) => { field.removeAttribute('aria-invalid'); document.getElementById(id).textContent = ''; }); }
form.addEventListener('input', () => { success.hidden = true; });
form.addEventListener('change', () => { success.hidden = true; });
form.addEventListener('submit', event => {
  event.preventDefault(); clearErrors(); success.hidden = true;
  const errors = [form.elements.parent.value.trim().length < 2 ? 'Vui lòng nhập tên từ 2 ký tự.' : '', !form.elements.email.value.trim() || !form.elements.email.validity.valid ? 'Vui lòng nhập email hợp lệ, ví dụ ban@example.com.' : '', !age.value ? 'Vui lòng chọn độ tuổi của bé.' : '', !chosen.value ? 'Vui lòng chọn một lớp học.' : chosen.selectedOptions[0].dataset.age !== age.value ? 'Vui lòng chọn lớp phù hợp với độ tuổi của bé.' : ''];
  let firstInvalid;
  fields.forEach(([field, id], index) => { if (errors[index]) { field.setAttribute('aria-invalid', 'true'); document.getElementById(id).textContent = errors[index]; firstInvalid ||= field; } });
  if (firstInvalid) { firstInvalid.focus(); return; }
  success.textContent = `✓ Biểu mẫu hợp lệ! Bạn đã thử chọn lớp “${chosen.value}” cho bé ${age.selectedOptions[0].textContent}. Đây chỉ là xác nhận trên trang: chưa gửi thông tin và chưa đăng ký chỗ học.`;
  success.hidden = false; success.focus();
});
