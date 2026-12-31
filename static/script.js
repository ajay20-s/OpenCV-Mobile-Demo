const input=document.getElementById("image");
const nameLabel=document.getElementById("fileName");
const previewBox=document.getElementById("previewBox");
const preview=document.getElementById("preview");
input.addEventListener("change",()=>{
  const file=input.files && input.files[0];
  if(!file)return;
  nameLabel.textContent=file.name;
  preview.src=URL.createObjectURL(file);
  previewBox.hidden=false;
});
document.querySelectorAll(".option").forEach(card=>{
  card.addEventListener("click",()=>{
    document.querySelectorAll(".option").forEach(x=>x.classList.remove("active"));
    card.classList.add("active");
    card.querySelector("input").checked=true;
  });
});
