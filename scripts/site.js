"use strict";
const dialog=document.getElementById("preview"), image=dialog.querySelector("img");
for(const button of document.querySelectorAll(".zoom")) { button.addEventListener("click",()=>{ if(button.dataset.image!=="assets/synthetic-led-schematic.png") return; image.src=button.dataset.image; image.alt=button.querySelector("img").alt; dialog.showModal(); }); }
dialog.querySelector(".close").addEventListener("click",()=>dialog.close());
dialog.addEventListener("click",event=>{if(event.target===dialog)dialog.close();});
