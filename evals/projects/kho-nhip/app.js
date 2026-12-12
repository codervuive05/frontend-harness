const products = [
  {sku:'DG-042',name:'Thùng carton 5 lớp đựng hàng dễ vỡ · 40 × 30 × 25 cm',group:'Đóng gói',location:'A1-03',qty:0,min:100,unit:'thùng',supplier:'Bao bì An Phát'},
  {sku:'BH-018',name:'Găng tay bảo hộ chống cắt cấp độ 5 · cỡ L',group:'Bảo hộ',location:'C2-01',qty:18,min:50,unit:'đôi',supplier:'Bảo hộ Bình Minh'},
  {sku:'DG-007',name:'Băng keo trong đóng thùng 48 mm · cuộn 100 yard',group:'Đóng gói',location:'A2-02',qty:42,min:120,unit:'cuộn',supplier:'Bao bì An Phát'},
  {sku:'VT-031',name:'Giấy in nhiệt mã vận đơn tự dính 100 × 150 mm',group:'Vật tư vận hành',location:'B1-04',qty:29,min:40,unit:'cuộn',supplier:'Vật tư Nam Việt'},
  {sku:'DG-023',name:'Túi đóng hàng chống nước màu xám · 32 × 45 cm',group:'Đóng gói',location:'A3-01',qty:1200,min:500,unit:'túi',supplier:'Bao bì An Phát'},
  {sku:'VT-009',name:'Dao rọc giấy khóa tự động có lưỡi thay thế 18 mm',group:'Vật tư vận hành',location:'B2-02',qty:65,min:30,unit:'cái',supplier:'Vật tư Nam Việt'},
  {sku:'BH-025',name:'Áo phản quang lưới thoáng khí hai sọc · cỡ XL',group:'Bảo hộ',location:'C1-02',qty:55,min:25,unit:'áo',supplier:'Bảo hộ Bình Minh'},
  {sku:'DG-039',name:'Màng quấn pallet PE trong suốt · khổ 50 cm',group:'Đóng gói',location:'A4-01',qty:180,min:80,unit:'cuộn',supplier:'Bao bì An Phát'}
];
const $ = id => document.getElementById(id);
const format = number => number.toLocaleString('vi-VN');
const normalize = value => value.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/g,'d');
const status = p => p.qty===0 ? ['zero','● Hết hàng'] : p.qty<p.min ? ['low','↓ Cần nhập'] : ['ok','✓ Đủ hàng'];
function render(){
 const query=normalize($('search').value.trim());
 const list=products.filter(p=>(!query || normalize(p.name+' '+p.sku).includes(query)) && (!$('category').value || p.group===$('category').value) && (!$('status').value || ($('status').value==='low' ? p.qty<p.min : $('status').value==='zero' ? p.qty===0 : p.qty>=p.min)));
 $('rows').innerHTML=list.map(p=>{const [state,label]=status(p);return `<tr><td><button class="product" data-sku="${p.sku}" aria-haspopup="dialog">${p.name}</button><span class="sku">${p.sku} · ${p.group}</span></td><td>${p.location}</td><td class="number"><span class="quantity">${format(p.qty)}</span><span class="unit">${p.unit}</span></td><td class="number">${format(p.min)}</td><td><span class="badge ${state}">${label}</span></td><td class="number refill">${p.qty<p.min ? '+'+format(p.min-p.qty):'—'}</td></tr>`}).join('');
 $('count').textContent=`Hiển thị ${list.length} / ${products.length} mặt hàng`;
 $('empty').hidden=!!list.length;
 document.querySelector('.table-wrap').hidden=!list.length;
}
function reset(){ $('filters').reset();render();$('search').focus(); }
$('filters').addEventListener('submit',event=>event.preventDefault());
$('search').addEventListener('input',render);
$('category').addEventListener('change',render);
$('status').addEventListener('change',render);
$('reset').addEventListener('click',reset);
$('empty-reset').addEventListener('click',reset);
$('rows').addEventListener('click',event=>{const button=event.target.closest('[data-sku]');if(!button)return;const p=products.find(p=>p.sku===button.dataset.sku);const [state,label]=status(p);$('detail-content').innerHTML=`<h2 id="detail-title">${p.name}</h2><p>${p.sku} · ${p.group}</p><div class="detail-stats"><div><span>Tồn kho (${p.unit})</span><strong>${format(p.qty)}</strong></div><div><span>Cần bổ sung (${p.unit})</span><strong>${format(Math.max(0,p.min-p.qty))}</strong></div></div><dl><dt>Tình trạng</dt><dd><span class="badge ${state}">${label}</span></dd><dt>Vị trí lưu kho</dt><dd>${p.location}</dd><dt>Tồn tối thiểu</dt><dd>${format(p.min)} ${p.unit}</dd><dt>Nhà cung cấp</dt><dd>${p.supplier}</dd><dt>Kiểm đếm gần nhất</dt><dd>12/12/2026 · 08:30</dd></dl>`;$('details').showModal();});
$('close').addEventListener('click',()=>$('details').close());
$('done').addEventListener('click',()=>$('details').close());
render();
