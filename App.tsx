import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import AppLayout from './components/layout/AppLayout'
import Landing from './pages/Landing'
import Dashboard from './pages/Dashboard'
import AgentMonitor from './pages/AgentMonitor'
import AgentWorkspace from './pages/AgentWorkspace'
import ThreatDetection from './pages/ThreatDetection'
import RiskIntelligence from './pages/RiskIntelligence'
import SecurityCopilot from './pages/SecurityCopilot'
import ApprovalCenter from './pages/ApprovalCenter'
import IncidentInvestigation from './pages/IncidentInvestigation'
import SecuritySandbox from './pages/SecuritySandbox'
import SecurityPolicies from './pages/SecurityPolicies'

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        {/* Landing Page */}
        <Route path="/" element={<Landing />} />

        {/* App Shell */}
        <Route element={<AppLayout />}>
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/agents" element={<AgentMonitor />} />
          <Route path="/workspace" element={<AgentWorkspace />} />
          <Route path="/threats" element={<ThreatDetection />} />
          <Route path="/risk" element={<RiskIntelligence />} />
          <Route path="/copilot" element={<SecurityCopilot />} />
          <Route path="/approvals" element={<ApprovalCenter />} />
          <Route path="/incidents" element={<IncidentInvestigation />} />
          <Route path="/sandbox" element={<SecuritySandbox />} />
          <Route path="/policies" element={<SecurityPolicies />} />
        </Route>

        {/* Fallback */}
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </BrowserRouter>
  )
}
