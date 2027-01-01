const API_BASE_URL = "http://127.0.0.1:8000";

export async function shortenUrl(originalUrl) {
  try {
    const response = await fetch(`${API_BASE_URL}/api/v1/urls/`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        original_url: originalUrl,
      }),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(
        typeof data.detail === "string"
          ? data.detail
          : "Unable to shorten the URL. Please check your input."
      );
    }

    return data;

  } catch (error) {
    if (error instanceof TypeError) {
      throw new Error(
        "Unable to connect to the server. Please try again later."
      );
    }

    throw error;
  }
}
