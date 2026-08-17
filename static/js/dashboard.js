document.addEventListener('DOMContentLoaded', function(){
  // animate progress bars
  document.querySelectorAll('.progress-bar .fill').forEach(function(el){
    var val = el.getAttribute('data-val') || '0';
    setTimeout(function(){ el.style.width = val + '%'; }, 100);
  });
  document.querySelectorAll('.skill-chip .bar .fill').forEach(function(el){
    var val = el.getAttribute('data-val') || '0';
    setTimeout(function(){ el.style.width = val + '%'; }, 150);
  });
});
