export const DIRECT_API_URL = "http://127.0.0.1:8000";

export function getApiBase() {
  // When running under Vite dev server (port 5173), use the /api proxy so
  // SameSite cookie flows (Lab 14 CSRF) work seamlessly on localhost.
  if (typeof window !== "undefined" && window.location.port === "5173") {
    return "/api";
  }
  return "";
}

export function buildUrl(path, direct = false) {
  const base = direct ? DIRECT_API_URL : getApiBase();
  return `${base}${path}`;
}

export async function apiRequest(
  path,
  {
    method = "GET",
    token = null,
    headers = {},
    body = undefined,
    isFormData = false,
    credentials = "same-origin",
    direct = false,
  } = {}
) {
  const url = buildUrl(path, direct);
  const reqHeaders = { ...headers };
  if (token) {
    reqHeaders.Authorization = `Bearer ${token}`;
  }

  let reqBody = undefined;
  if (isFormData) {
    reqBody = body;
  } else if (body !== undefined) {
    reqHeaders["Content-Type"] = reqHeaders["Content-Type"] || "application/json";
    reqBody = typeof body === "string" ? body : JSON.stringify(body);
  }

  try {
    const res = await fetch(url, {
      method,
      headers: reqHeaders,
      body: reqBody,
      credentials,
    });
    const rawText = await res.text();
    let data = rawText;
    try {
      data = rawText ? JSON.parse(rawText) : null;
    } catch {
      // Keep non-JSON text as-is.
    }
    const respHeaders = {};
    res.headers.forEach((value, key) => {
      respHeaders[key] = value;
    });
    return {
      method,
      url,
      status: res.status,
      ok: res.ok,
      headers: respHeaders,
      data,
      rawText,
    };
  } catch (err) {
    return {
      method,
      url,
      status: 0,
      ok: false,
      headers: {},
      data: null,
      rawText: "",
      error: String(err),
    };
  }
}

export function b64url(obj) {
  const bytes = new TextEncoder().encode(JSON.stringify(obj));
  let bin = "";
  bytes.forEach((b) => {
    bin += String.fromCharCode(b);
  });
  return btoa(bin).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}

export async function quickLogin(username, password) {
  return apiRequest("/auth/login", {
    method: "POST",
    body: { username, password },
  });
}

export async function quickRegister(username, password) {
  return apiRequest("/auth/register", {
    method: "POST",
    body: { username, password },
  });
}
