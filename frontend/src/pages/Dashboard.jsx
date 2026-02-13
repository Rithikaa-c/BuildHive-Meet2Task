/**
 * Dashboard Page
 * Text area for meeting notes, Extract button, and output table/cards.
 * Displays Action Item, Responsible Person, Deadline.
 */
import { useState } from 'react';
import Navbar from '../components/Navbar';
import Card from '../components/Card';
import Button from '../components/Button';

/**
 * Aggressive client-side extraction - extracts ALL possible action items.
 */
function extractActionItemsClient(notes) {
  const items = [];
  const text = notes.trim().replace(/\s+/g, ' ');
  if (!text) return [];

  const DAY_NAMES = new Set(['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']);
  const COMMITMENT = /\b(?:will|agreed\s+to|plans?\s+to|mentioned\s+(?:she|he)\s+will|committed\s+to|needs?\s+to|(?:is|are)\s+going\s+to|scheduled\s+to|tasked\s+with|intends?\s+to|promised?\s+(?:to\s+)?|decided\s+to|coordinating|sending|updating|sharing|reviewing|meeting|follow\s+up|noted\s+(?:that\s+)?)\b/i;

  const cap = (s) => (s && s[0]) ? s[0].toUpperCase() + s.slice(1) : '';

  const extractDeadline = (t) => {
    const m0 = t.match(/([A-Za-z]+\s+\d{1,2}(?:st|nd|rd|th)?(?:\s+\d{4})?)\b/i);
    if (m0) return m0[1].trim();
    const patterns = [
      /\bby\s+((?:next|this)\s+(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*(?:\s+at\s+\d{1,2}\s*(?::\d{2})?\s*(?:AM|PM)?)?)/i,
      /\bby\s+(Friday|Monday|Tuesday|Wednesday|Thursday|Saturday|Sunday)\b/i,
      /\bby\s+([A-Za-z]+\s+\d{1,2}(?:st|nd|rd|th)?(?:\s*,?\s*\d{4})?)/i,
      /\bby\s+(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})/,
      /((?:next|this)\s+(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*(?:\s+at\s+\d{1,2}\s*(?::\d{2})?\s*(?:AM|PM)?)?)(?=\s+to\s+)/i,
      /((?:next|this)\s+(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*)\b/i,
      /\bon\s+([A-Za-z]+\s+\d{1,2}(?:st|nd|rd|th)?(?:\s*,?\s*\d{4})?)/i,
      /([A-Za-z]+\s+\d{1,2}(?:st|nd|rd|th)?(?:\s+\d{4})?)\b/i,
    ];
    for (const p of patterns) {
      const m = t.match(p);
      if (m) return m[1].trim();
    }
    return null;
  };

  const extractPerson = (t) => {
    if (/team\s+(?:plans|agreed|will)/i.test(t)) return 'Team';
    const m = t.match(/([A-Z][a-z]+)\s+(?:mentioned|stated|noted)\s+(?:she|he)\s+will/i);
    if (m && !DAY_NAMES.has(m[1].toLowerCase())) return m[1];
    const m2 = t.match(/([A-Z][a-z]+)\s+(?:will|agreed\s+to|plans?\s+to|promised|committed\s+to)/i);
    if (m2 && !DAY_NAMES.has(m2[1].toLowerCase())) return m2[1];
    const m3 = t.match(/([A-Z][a-z]+)\s+(?:to\s+)?(?:promise|send|update|coordinate|share)/i);
    if (m3 && !DAY_NAMES.has(m3[1].toLowerCase())) return m3[1];
    const m4 = t.match(/([A-Z][a-z]+)\s+noted\s+/i);
    if (m4) return m4[1];
    if (/all\s+agreed/i.test(t)) return 'Team';
    return 'Unassigned';
  };

  const extractTasks = (t) => {
    const tasks = [];
    let m = t.match(/(?:mentioned|stated|noted)\s+(?:she|he)\s+will\s+(.+?)(?:\.|$)/i);
    if (m) { tasks.push(cap(m[1].trim().replace(/\.$/, ''))); return tasks; }
    m = t.match(/agreed\s+to\s+send\s+([^,.]+?)(?:\s+by\s+|\s+on\s+|\.|$)/i);
    if (m) { tasks.push(cap(`Send ${m[1].trim()}`)); return tasks; }
    m = t.match(/agreed\s+to\s+(meet[^,.]+?)(?:\s+on\s+|\.|$)/i);
    if (m) { tasks.push(cap(m[1].trim())); return tasks; }
    m = t.match(/will\s+([^,.]+?)\s+and\s+([^,.]+?)(?:\s+by\s+|\s+on\s+|\.|$)/i);
    if (m) { tasks.push(cap(m[1].trim())); tasks.push(cap(m[2].trim())); return tasks; }
    m = t.match(/will\s+(update|send|share|coordinate|meet|review|follow\s+up)(?:\s+with\s+[^,.]+)?\s*([^,.]*?)(?:\s+by\s+|\s+on\s+|\s+next\s+|\s+\d|\.|$)/i);
    if (m) { tasks.push(cap(`${m[1]} ${m[2].trim()}`.trim())); return tasks; }
    m = t.match(/will\s+(.+?)(?:\s+by\s+|\s+on\s+|\s+next\s+|\s+\d|\.|$)/i);
    if (m) { tasks.push(cap(m[1].trim())); return tasks; }
    m = t.match(/plans?\s+to\s+(meet[^,.]+?to\s+[^,.\n]+)/i);
    if (m) { tasks.push(cap(m[1].trim())); return tasks; }
    m = t.match(/plans?\s+to\s+(meet[^,.]+?)(?:\s+on\s+|\.|$)/i);
    if (m) { tasks.push(cap(m[1].trim())); return tasks; }
    m = t.match(/plans?\s+to\s+([^,.]+?)(?:\s+on\s+|\.|$)/i);
    if (m) { tasks.push(cap(m[1].trim())); return tasks; }
    m = t.match(/promise(?:d)?\s+(?:to\s+)?(?:provide\s+)?(?:an?\s+)?(updated\s+\w+)/i);
    if (m) { tasks.push(`Provide ${m[1]}`); return tasks; }
    m = t.match(/noted\s+(?:that\s+)?(?:the\s+)?(\w+)\s+needs\s+to\s+be\s+finalized/i);
    if (m) { tasks.push(`Finalize ${m[1]}`); return tasks; }
    m = t.match(/agreed\s+to\s+(meet[^,.]+)/i);
    if (m) { tasks.push(cap(m[1].trim())); return tasks; }
    m = t.match(/(?:to\s+)?(coordinate|send|update|share|review|meet)\s+(.+?)(?:\s+by\s+|\s+on\s+|\s+next\s+|\.|$)/i);
    if (m) { tasks.push(cap(`${m[1]} ${m[2].trim()}`)); return tasks; }
    return [];
  };

  const clauses = text.split(/[.;]/).map((s) => s.trim()).filter((s) => s.length > 10 && COMMITMENT.test(s));

  for (const clause of clauses) {
    const tasks = extractTasks(clause);
    const person = extractPerson(clause);
    const deadline = extractDeadline(clause);
    for (const task of tasks) {
      if (task) items.push({ task, person, deadline });
    }
  }

  return items.slice(0, 25);
}

export default function Dashboard() {
  const [notes, setNotes] = useState('');
  const [actionItems, setActionItems] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleExtract = async () => {
    setError(null);
    if (!notes.trim()) {
      setError('Please paste your meeting notes first.');
      return;
    }

    setLoading(true);
    try {
      const res = await fetch('/api/extract', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ notes: notes.trim() }),
      });

      if (!res.ok) throw new Error('API request failed');
      const data = await res.json();
      setActionItems(data.action_items || []);
    } catch {
      // Fallback: extract client-side when API is unavailable
      const items = extractActionItemsClient(notes.trim());
      setActionItems(items);
      if (items.length > 0) {
        setError(null);
      } else {
        setError('Could not extract action items from the notes.');
      }
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen gradient-bg flex flex-col">
      <Navbar variant="auth" />

      <main className="flex-1 px-4 py-8 sm:py-12 max-w-4xl mx-auto w-full">
        <h1 className="text-2xl font-semibold text-gray-900 mb-6">Extract Action Items</h1>

        {/* Input Section */}
        <Card className="mb-8">
          <label htmlFor="notes" className="block text-sm font-medium text-gray-700 mb-3">
            Meeting notes
          </label>
          <textarea
            id="notes"
            value={notes}
            onChange={(e) => setNotes(e.target.value)}
            placeholder="Paste your meeting notes here...

Example:
- John to send the report by Friday
- Sarah: follow up with client next week
- Action item: Update documentation (assigned to Mike)"
            rows={10}
            className="w-full px-4 py-3 rounded-lg border border-gray-200 bg-white shadow-card focus:ring-2 focus:ring-primary-500 focus:border-primary-500 transition-shadow outline-none resize-y"
          />
          <Button
            variant="primary"
            onClick={handleExtract}
            disabled={loading}
            className="mt-4"
          >
            {loading ? 'Extracting...' : 'Extract Action Items'}
          </Button>
          {error && (
            <p className="mt-4 text-sm text-red-600">{error}</p>
          )}
        </Card>

        {/* Output Section - Card layout */}
        {actionItems.length > 0 && (
          <div>
            <h2 className="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
              <svg className="w-5 h-5 text-amber-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-3 7h3m-3 4h3m-6-4h.01M9 16h.01" />
              </svg>
              Action Items
            </h2>
            <div className="space-y-4">
              {actionItems.map((item, idx) => (
                <div
                  key={idx}
                  className="bg-white rounded-xl shadow-soft border border-gray-100 p-5"
                >
                  <div className="flex items-start gap-3 mb-3">
                    <svg className="w-5 h-5 text-red-500 flex-shrink-0 mt-0.5" fill="currentColor" viewBox="0 0 24 24">
                      <path d="M16 12V4h1V2H7v2h1v8l-2 2v2h5.2v6h1.6v-6H18v-2l-2-2z" />
                    </svg>
                    <div>
                      <span className="text-gray-600 text-sm">Task: </span>
                      <span className="text-gray-900 font-medium">{item.task}</span>
                    </div>
                  </div>
                  <div className="flex items-center gap-3 mb-3">
                    <svg className="w-5 h-5 text-violet-600 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
                    </svg>
                    <span className="text-gray-600 text-sm">Assigned To: </span>
                    <span className="text-gray-900 font-medium">{item.person}</span>
                  </div>
                  <div className="flex items-center gap-3">
                    <svg className="w-5 h-5 text-orange-500 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                    </svg>
                    <span className="text-gray-600 text-sm">Deadline: </span>
                    <span className="inline-block px-3 py-1 bg-gray-100 rounded-full text-gray-800 text-sm font-medium">
                      {item.deadline ?? '—'}
                    </span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Empty state - show cards layout hint when no results */}
        {actionItems.length === 0 && !loading && !error && (
          <Card>
            <p className="text-gray-500 text-center py-8">
              Paste your meeting notes above and click &quot;Extract Action Items&quot; to see results.
            </p>
          </Card>
        )}
      </main>
    </div>
  );
}
