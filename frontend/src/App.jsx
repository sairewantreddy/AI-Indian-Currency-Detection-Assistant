import { useEffect, useMemo, useRef, useState } from "react";
import axios from "axios";
import {
  Camera,
  IndianRupee,
  LoaderCircle,
  Mic,
  Radio,
  RefreshCw,
  Sparkles,
  Volume2,
} from "lucide-react";

import "./App.css";

const API_URL = "http://127.0.0.1:8000";

function shouldShowCameraFor(nextState) {
  const nextStatus = nextState.status || "Ready";
  const nextStopped = nextStatus.toLowerCase().includes("stopped");

  return (
    nextState.listening &&
    !nextStopped &&
    /detecting|camera|calculation/i.test(nextStatus)
  );
}

function App() {
  const [state, setState] = useState({
    listening: false,
    command: "---",
    status: "Ready",
    total: "---",
  });
  const [starting, setStarting] = useState(false);
  const [resetting, setResetting] = useState(false);
  const [error, setError] = useState("");
  const [cameraRunId, setCameraRunId] = useState(0);
  const pollingRef = useRef(null);
  const cameraVisibleRef = useRef(false);

  const normalizedStatus = state.status || "Ready";
  const normalizedCommand = state.command || "---";
  const isStopped = normalizedStatus.toLowerCase().includes("stopped");
  const showCamera = shouldShowCameraFor(state);

  const assistantMode = useMemo(() => {
    if (error) return "Offline";
    if (starting) return "Starting";
    if (state.listening) return "Active";
    if (isStopped) return "Stopped";
    return "Ready";
  }, [error, isStopped, starting, state.listening]);

  function stopPolling() {
    if (pollingRef.current) {
      window.clearInterval(pollingRef.current);
      pollingRef.current = null;
    }
  }

  async function refreshState() {
    const response = await axios.get(`${API_URL}/state`);
    const nextState = response.data;
    const nextShowCamera = shouldShowCameraFor(nextState);

    if (nextShowCamera && !cameraVisibleRef.current) {
      setCameraRunId(Date.now());
    }

    cameraVisibleRef.current = nextShowCamera;

    setState(nextState);
    setError("");

    if ((nextState.status || "").toLowerCase().includes("stopped")) {
      stopPolling();
    }
  }

  function startPolling() {
    if (pollingRef.current) return;

    refreshState().catch(() => {
      setError("Backend is not responding");
    });

    pollingRef.current = window.setInterval(() => {
      refreshState().catch(() => {
        setError("Backend is not responding");
      });
    }, 900);
  }

  async function startAssistant() {
    if (state.listening || starting || resetting) return;

    setStarting(true);
    setError("");

    try {
      await axios.get(`${API_URL}/listen`);
      setState((currentState) => ({
        ...currentState,
        listening: true,
        status: "Listening...",
      }));
      await refreshState();
      startPolling();
    } catch {
      setError("Start the FastAPI server on port 8000, then try again");
    } finally {
      setStarting(false);
    }
  }

  async function resetAssistant() {
    if (resetting) return;

    setResetting(true);
    setError("");
    stopPolling();
    cameraVisibleRef.current = false;
    setCameraRunId((currentRunId) => currentRunId + 1);
    setState({
      listening: false,
      command: "---",
      status: "Resetting...",
      total: "---",
    });

    try {
      const response = await axios.post(`${API_URL}/reset`);
      setState(response.data);
    } catch {
      setState({
        listening: false,
        command: "---",
        status: "Ready",
        total: "---",
      });
      setError("Could not reset backend. Check that FastAPI is running.");
    } finally {
      setResetting(false);
    }
  }

  useEffect(() => {
    function resetBeforeUnload() {
      fetch(`${API_URL}/reset`, {
        method: "POST",
        keepalive: true,
      }).catch(() => {});
    }

    window.addEventListener("beforeunload", resetBeforeUnload);

    return () => {
      window.removeEventListener("beforeunload", resetBeforeUnload);
      stopPolling();
    };
  }, []);

  return (
    <main className="app">
      <section className="shell">
        <header className="topbar">
          <div className="brand">
            <div className="brand-icon" aria-hidden="true">
              <Sparkles />
            </div>
            <div>
              <h1>AI Currency Assistant</h1>
              <p>Voice controlled Indian currency counter</p>
            </div>
          </div>

          <div className={`mode-pill ${assistantMode.toLowerCase()}`}>
            <Radio />
            <span>{assistantMode}</span>
          </div>
        </header>

        <section className="workspace">
          <div className="camera-panel">
            <div className="camera-toolbar">
              <div>
                <span className="label">Camera</span>
                <strong>{showCamera ? "Live detection" : "Waiting"}</strong>
              </div>
              <Camera />
            </div>

            <div className="camera-frame">
              {showCamera ? (
                <img
                  className="camera"
                  src={`${API_URL}/video?run=${cameraRunId}`}
                  alt="Live currency detection feed"
                />
              ) : (
                <div className="empty-camera">
                  <Camera />
                  <span>Camera feed will appear after voice start command</span>
                </div>
              )}
            </div>
          </div>

          <aside className="assistant-panel">
            <div className="panel-heading">
              <span className="label">Assistant</span>
              <h2>{normalizedStatus}</h2>
            </div>

            {error && <div className="alert">{error}</div>}

            <div className="info-grid">
              <div className="info-tile command-tile">
                <Volume2 />
                <span className="label">Last command</span>
                <strong>{normalizedCommand}</strong>
              </div>

              <div className="info-tile total-tile">
                <IndianRupee />
                <span className="label">Total amount</span>
                <strong>
                  {state.total && state.total !== "---" ? state.total : "---"}
                </strong>
              </div>
            </div>

            <div className="button-row">
              <button
                className="start-button"
                type="button"
                onClick={startAssistant}
                disabled={starting || resetting || state.listening}
              >
                {starting ? (
                  <LoaderCircle className="spin" />
                ) : (
                  <Mic />
                )}
                <span>
                  {starting
                    ? "Starting..."
                    : state.listening
                      ? "Listening Continuously"
                      : "Start Voice Input"}
                </span>
              </button>

              <button
                className="reset-button"
                type="button"
                onClick={resetAssistant}
                disabled={resetting}
                aria-label="Reset assistant"
                title="Reset assistant"
              >
                {resetting ? (
                  <LoaderCircle className="spin" />
                ) : (
                  <RefreshCw />
                )}
                <span>{resetting ? "Resetting..." : "Reset"}</span>
              </button>
            </div>
          </aside>
        </section>
      </section>
    </main>
  );
}

export default App;
