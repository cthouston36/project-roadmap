const calendarEl = document.querySelector("#calendar");
const labelEl = document.querySelector("#calendar-label");
const ownerFilterEl = document.querySelector("#owner-filter");
const prevButton = document.querySelector("#prev-month");
const nextButton = document.querySelector("#next-month");

let currentDate = new Date();
let events = [];

const dayNames = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];

function eventClass(event) {
  return ["calendar-event", event.type, event.state].filter(Boolean).join(" ");
}

function formatMonth(date) {
  return date.toLocaleDateString(undefined, { month: "long", year: "numeric" });
}

function sameDay(date, isoDate) {
  return date.toISOString().slice(0, 10) === isoDate;
}

function renderCalendar() {
  const year = currentDate.getFullYear();
  const month = currentDate.getMonth();
  const firstDay = new Date(year, month, 1);
  const lastDay = new Date(year, month + 1, 0);
  const startOffset = firstDay.getDay();

  labelEl.textContent = formatMonth(currentDate);
  calendarEl.innerHTML = "";

  dayNames.forEach((day) => {
    const cell = document.createElement("div");
    cell.className = "calendar-cell calendar-day-name";
    cell.textContent = day;
    calendarEl.appendChild(cell);
  });

  for (let i = 0; i < startOffset; i += 1) {
    const cell = document.createElement("div");
    cell.className = "calendar-cell";
    calendarEl.appendChild(cell);
  }

  for (let day = 1; day <= lastDay.getDate(); day += 1) {
    const date = new Date(year, month, day);
    const cell = document.createElement("div");
    cell.className = "calendar-cell";

    const dateLabel = document.createElement("span");
    dateLabel.className = "calendar-date";
    dateLabel.textContent = day;
    cell.appendChild(dateLabel);

    events.filter((event) => sameDay(date, event.date)).forEach((event) => {
      const link = document.createElement("a");
      link.className = eventClass(event);
      link.href = event.url;
      link.textContent = event.title;
      link.title = `${event.owner}${event.project ? ` - ${event.project}` : ""}`;
      cell.appendChild(link);
    });

    calendarEl.appendChild(cell);
  }
}

async function loadEvents() {
  const params = new URLSearchParams();
  if (ownerFilterEl.value) {
    params.set("owner_id", ownerFilterEl.value);
  }
  const response = await fetch(`/calendar/events?${params.toString()}`);
  events = await response.json();
  renderCalendar();
}

prevButton.addEventListener("click", () => {
  currentDate = new Date(currentDate.getFullYear(), currentDate.getMonth() - 1, 1);
  renderCalendar();
});

nextButton.addEventListener("click", () => {
  currentDate = new Date(currentDate.getFullYear(), currentDate.getMonth() + 1, 1);
  renderCalendar();
});

ownerFilterEl.addEventListener("change", loadEvents);

loadEvents();

