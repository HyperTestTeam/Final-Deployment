const API_BASE_URL = (
  import.meta.env.VITE_API_BASE_URL || "https://final-deployment-1-vvdi.onrender.com"
).replace(/\/+$/, "");

/** Build a full backend API URL from an endpoint path. */
export function apiUrl(path) {
  const normalizedPath = path.startsWith("/") ? path : `/${path}`;
  return `${API_BASE_URL}${normalizedPath}`;
}
