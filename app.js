const canvas = document.getElementById("presentation");
const context = canvas.getContext("2d");
const colors = ["#14b8a6", "#f97316", "#2563eb", "#84cc16", "#0f172a"];

let particles = [];

function resize() {
  const ratio = window.devicePixelRatio || 1;
  canvas.width = Math.floor(window.innerWidth * ratio);
  canvas.height = Math.floor(window.innerHeight * ratio);
  canvas.style.width = window.innerWidth + "px";
  canvas.style.height = window.innerHeight + "px";
  context.setTransform(ratio, 0, 0, ratio, 0, 0);

  particles = Array.from({ length: 70 }, (_, index) => ({
    x: Math.random() * window.innerWidth,
    y: Math.random() * window.innerHeight,
    radius: 4 + Math.random() * 18,
    speed: 0.3 + Math.random() * 0.8,
    angle: Math.random() * Math.PI * 2,
    color: colors[index % colors.length]
  }));
}

function draw(time) {
  const width = window.innerWidth;
  const height = window.innerHeight;

  const gradient = context.createLinearGradient(0, 0, width, height);
  gradient.addColorStop(0, "#ecfeff");
  gradient.addColorStop(0.52, "#f8fafc");
  gradient.addColorStop(1, "#fff7ed");
  context.fillStyle = gradient;
  context.fillRect(0, 0, width, height);

  particles.forEach((particle, index) => {
    particle.x += Math.cos(particle.angle) * particle.speed;
    particle.y += Math.sin(particle.angle) * particle.speed;
    particle.angle += Math.sin(time / 900 + index) * 0.014;

    if (particle.x < -30) particle.x = width + 30;
    if (particle.x > width + 30) particle.x = -30;
    if (particle.y < -30) particle.y = height + 30;
    if (particle.y > height + 30) particle.y = -30;

    context.beginPath();
    context.arc(particle.x, particle.y, particle.radius, 0, Math.PI * 2);
    context.fillStyle = particle.color + "55";
    context.fill();
  });

  requestAnimationFrame(draw);
}

window.addEventListener("resize", resize);
resize();
requestAnimationFrame(draw);
