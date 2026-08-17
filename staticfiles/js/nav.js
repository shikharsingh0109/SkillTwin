document.addEventListener('click', function(e){
  var t = e.target;
  // nav toggle
  if(t.closest && t.closest('.nav-toggle')){
    var nav = document.querySelector('.nav nav');
    if(nav) nav.classList.toggle('mobile-open');
    return;
  }
  // avatar menu toggle
  if(t.closest && t.closest('.avatar-btn')){
    var menu = t.closest('.avatar-menu');
    menu.classList.toggle('open');
    return;
  }
  // click outside closes avatar menu
  var open = document.querySelector('.avatar-menu.open');
  if(open && !t.closest('.avatar-menu')){
    open.classList.remove('open');
  }
});
