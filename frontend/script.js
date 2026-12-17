const $ = (id) => document.getElementById(id);
let currentCustomer = "rahul";
let busy = false;

function toast(message) {
  const el = $("toast");
  el.textContent = message;
  el.classList.add("show");
  setTimeout(() => el.classList.remove("show"), 2800);
}
function setCustomer(id) {
  currentCustomer = id.trim();
  $("customerId").value = currentCustomer;
  $("customerLabel").textContent = currentCustomer;
  $("profileId").textContent = currentCustomer;
  $("customerTitle").textContent = currentCustomer.charAt(0).toUpperCase() + currentCustomer.slice(1);
  $("profileName").textContent = currentCustomer.charAt(0).toUpperCase() + currentCustomer.slice(1);
  $("customerAvatar");
}
function addMessage(role, text) {
  $("emptyState")?.remove();
  const wrap = document.createElement("div");
  wrap.className = `message ${role}`;
  const meta = document.createElement("div");
  meta.className = "message-meta";
  meta.textContent = `${role === "user" ? "Customer" : "RecallCX"} · ${new Date().toLocaleTimeString([], {hour:"2-digit", minute:"2-digit"})}`;
  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text;
  wrap.append(meta, bubble);
  $("messages").appendChild(wrap);
  $("messages").scrollTop = $("messages").scrollHeight;
}
function setBusy(value) {
  busy = value;
  $("sendButton").disabled = value;
  $("sendButton").textContent = value ? "Working…" : "Send message ↗";
}
async function api(url, options={}) {
  const response = await fetch(url, {
    headers: {"Content-Type":"application/json"},
    ...options
  });
  const data = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(data.detail || `Request failed (${response.status})`);
  return data;
}
async function loadHistory() {
  const id = $("customerId").value.trim();
  if (!id) return toast("Enter a customer ID first.");
  setCustomer(id);
  try {
    const data = await api(`/history/${encodeURIComponent(currentCustomer)}`);
    const list = $("memoryList");
    list.replaceChildren();
    if (!data.memories.length) {
      list.innerHTML = '<div class="memory-empty">No relevant memories found for this customer yet.</div>';
    } else {
      data.memories.forEach(text => {
        const item = document.createElement("div");
        item.className = "memory-item";
        item.textContent = text;
        list.appendChild(item);
      });
    }
    toast(`Loaded ${data.memories.length} relevant memories.`);
  } catch (error) {
    toast(error.message);
  }
}
$("chatForm").addEventListener("submit", async (event) => {
  event.preventDefault();
  if (busy) return;
  const message = $("messageInput").value.trim();
  const customer = $("customerId").value.trim();
  if (!message || !customer) return toast("Enter a customer ID and message.");
  setCustomer(customer);
  addMessage("user", message);
  $("messageInput").value = "";
  setBusy(true);
  try {
    const data = await api("/chat", {method:"POST", body:JSON.stringify({customer_id:currentCustomer, message})});
    addMessage("assistant", data.reply);
    if (data.memories_used?.length) {
      $("memoryList").replaceChildren();
      data.memories_used.forEach(text => {
        const item = document.createElement("div");
        item.className = "memory-item";
        item.textContent = text;
        $("memoryList").appendChild(item);
      });
    }
  } catch (error) {
    addMessage("assistant", `I couldn't process this message right now. ${error.message}`);
  } finally {
    setBusy(false);
  }
});
$("loadHistory").addEventListener("click", loadHistory);
$("refreshHistory").addEventListener("click", loadHistory);
$("historyNav").addEventListener("click", loadHistory);
$("messageInput").addEventListener("keydown", event => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    $("chatForm").requestSubmit();
  }
});
$("seedDemo").addEventListener("click", async () => {
  const id = $("customerId").value.trim() || "rahul";
  setCustomer(id);
  try {
    await api("/demo/seed", {method:"POST", body:JSON.stringify({customer_id:id})});
    await loadHistory();
    toast("Demo history stored in Hindsight.");
  } catch (error) { toast(error.message); }
});
$("getInsights").addEventListener("click", async () => {
  try {
    $("insightText").textContent = "Generating summary…";
    const data = await api(`/insights/${encodeURIComponent(currentCustomer)}`);
    $("insightText").textContent = data.insights || "No insights were returned.";
  } catch (error) {
    $("insightText").textContent = error.message;
  }
});
$("recordResolution").addEventListener("click", async () => {
  const issue = prompt("Briefly describe the issue that support confirmed was resolved:");
  if (!issue) return;
  const resolution = prompt("What resolution did support confirm?");
  if (!resolution) return;
  try {
    await api("/resolution", {method:"POST", body:JSON.stringify({
      customer_id:currentCustomer, issue_summary:issue, resolution
    })});
    toast("Confirmed resolution stored in Hindsight.");
    await loadHistory();
  } catch (error) { toast(error.message); }
});
(async function checkHealth(){
  try {
    await api("/health");
    $("connectionText").textContent = "Backend connected";
    $("connectionText").previousElementSibling.style.background = "#6b9b83";
  } catch {
    $("connectionText").textContent = "Backend unavailable";
  }
})();
