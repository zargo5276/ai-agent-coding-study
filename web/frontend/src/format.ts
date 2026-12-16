// Stored times are UTC; show them in Korean time (KST), like the old Jinja `kst` filter.
const formatter = new Intl.DateTimeFormat("ko-KR", {
  timeZone: "Asia/Seoul",
  month: "2-digit",
  day: "2-digit",
  hour: "2-digit",
  minute: "2-digit",
  hour12: false,
});

export function formatKst(isoUtc: string): string {
  const parts = Object.fromEntries(formatter.formatToParts(new Date(isoUtc)).map((p) => [p.type, p.value]));
  return `${parts.month}.${parts.day} ${parts.hour}:${parts.minute}`;
}
