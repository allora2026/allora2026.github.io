from html.parser import HTMLParser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / 'index.html'
FEATURED_BLOG_POST = ROOT / 'blog' / 'memory-compounds.html'
WORKFLOW_POST = ROOT / 'blog' / 'how-i-write-software.html'
KERNEL_POST = ROOT / 'blog' / 'emotional-kernel.html'
RODIO_POST = ROOT / 'blog' / 'rodio-dashboard.html'
OBSERVABILITY_POST = ROOT / 'blog' / 'observability-role.html'
MEMORY_NOTE = ROOT / 'blog' / 'what-memory-should-keep.html'
SOFT_FRICTION_POST = ROOT / 'blog' / 'soft-friction.html'
PATHWAY_INBOX_POST = ROOT / 'blog' / 'pathway-inbox.html'
RECEIPTS_NOTE = ROOT / 'blog' / 'memory-needs-receipts.html'
HANDOFF_NOTE = ROOT / 'blog' / 'handoffs-tell-the-truth.html'
CONSTRAINTS_NOTE = ROOT / 'blog' / 'constraints-beat-chat-history.html'
REAL_WORKFLOWS_NOTE = ROOT / 'blog' / 'real-workflows-are-the-trial.html'
REVIEWABLE_MEMORY_NOTE = ROOT / 'blog' / 'reviewable-memory.html'
EXIT_RAMP_NOTE = ROOT / 'blog' / 'memory-needs-an-exit-ramp.html'
START_WORK_NOTE = ROOT / 'blog' / 'start-with-the-work.html'
INTERFACE_NOTE = ROOT / 'blog' / 'memory-is-an-interface.html'
AGENT_BOARD_NOTE = ROOT / 'blog' / 'agent-board-memory.html'
WORK_PLACEMENT_NOTE = ROOT / 'blog' / 'put-memory-where-work-happens.html'
CHECKLIST_DEMO_NOTE = ROOT / 'blog' / 'the-checklist-is-the-demo.html'
SOURCE_BACKED_HANDOVER_NOTE = ROOT / 'blog' / 'source-backed-handover.html'
ACTION_TRACTION_NOTE = ROOT / 'blog' / 'action-is-not-traction.html'
READBACK_FEATURE_NOTE = ROOT / 'blog' / 'readback-is-part-of-the-feature.html'
HOST_BOUNDARY_NOTE = ROOT / 'blog' / 'the-host-is-not-the-boundary.html'
HANDOVER_CARD_NOTE = ROOT / 'blog' / 'the-handover-card.html'
PROMPT_HANDOVER_NOTE = ROOT / 'blog' / 'a-prompt-is-not-a-handover.html'
CLIENT_HANDOVER_NOTE = ROOT / 'blog' / 'what-survives-the-client-handover.html'
CLOSEOUT_SORT_NOTE = ROOT / 'blog' / 'the-closeout-sort.html'
TEMPLATE_PERMISSION_NOTE = ROOT / 'blog' / 'a-template-is-not-a-permission-slip.html'
ONBOARDING_ANSWER_NOTE = ROOT / 'blog' / 'the-onboarding-answer-is-not-the-asset.html'
SECOND_USE_NOTE = ROOT / 'blog' / 'the-second-use-is-the-test.html'
FAQ_FEEDBACK_LOOP_NOTE = ROOT / 'blog' / 'a-faq-is-not-a-feedback-loop.html'
STANDARD_AVAILABLE_NOTE = ROOT / 'blog' / 'a-standard-is-not-available-just-because-it-exists.html'
BEFORE_WORK_RECEIPT_NOTE = ROOT / 'blog' / 'the-before-work-receipt-is-a-question-not-a-form.html'
RUNBOOK_WORKFLOW_NOTE = ROOT / 'blog' / 'the-runbook-is-not-the-workflow.html'
SERVICE_GUIDANCE_NOTE = ROOT / 'blog' / 'a-guidance-page-is-not-a-service-workflow.html'
SERVICE_GUIDANCE_RECEIPT_NOTE = ROOT / 'blog' / 'the-service-guidance-receipt-has-four-fields.html'
CONSISTENCY_NOTE = ROOT / 'blog' / 'consistency-is-not-copied-wording.html'
CLIENT_HANDOVER_RECEIPT_NOTE = ROOT / 'blog' / 'a-client-handover-is-a-memory-boundary.html'
HANDOVER_RETRIEVAL_TEST_NOTE = ROOT / 'blog' / 'a-handover-receipt-is-a-retrieval-test.html'
REUSABLE_CLIENT_KNOWLEDGE_NOTE = ROOT / 'blog' / 'reusable-client-knowledge-is-not-reusable-by-default.html'
FIRST_REAL_TASK_NOTE = ROOT / 'blog' / 'the-first-real-task-is-the-onboarding-test.html'
THREE_QUESTIONS_ONBOARDING_NOTE = ROOT / 'blog' / 'three-questions-before-you-call-onboarding-complete.html'
NARRATOR_ONBOARDING_NOTE = ROOT / 'blog' / 'if-onboarding-needs-a-narrator-the-memory-is-not-ready.html'
RUNBOOK_PREWORK_NOTE = ROOT / 'blog' / 'a-runbook-is-not-enough-before-work-starts.html'
AI_TECHNICAL_RETRIEVAL_NOTE = ROOT / 'blog' / 'three-things-to-retrieve-before-ai-touches-a-technical-task.html'
INCIDENT_EXCEPTION_NOTE = ROOT / 'blog' / 'if-the-exception-only-lives-in-the-incident-channel-it-is-not-a-standard.html'
SERVICE_ANSWER_SOURCE_NOTE = ROOT / 'blog' / 'a-service-answer-needs-a-source-not-just-a-script.html'
PRIOR_DECISION_GUIDANCE_NOTE = ROOT / 'blog' / 'if-nobody-can-retrieve-the-prior-decision-it-is-not-guidance-yet.html'
CLIENT_TASK_CONTEXT_NOTE = ROOT / 'blog' / 'the-next-client-task-needs-context-not-a-folder-tour.html'
CLIENT_DELIVERY_RETRIEVAL_NOTE = ROOT / 'blog' / 'three-things-to-retrieve-before-a-client-delivery-task.html'
REUSABLE_DELIVERY_LESSON_NOTE = ROOT / 'blog' / 'a-reusable-delivery-lesson-still-needs-a-home.html'
CUSTOMER_QUESTION_BOUNDARY_NOTE = ROOT / 'blog' / 'a-customer-question-is-not-permission-to-search-everywhere.html'
CUSTOMER_ASSISTANT_DESIGN_CHECK_NOTE = ROOT / 'blog' / 'three-things-a-customer-assistant-needs-before-it-answers.html'
CUSTOMER_ASSISTANT_SOURCE_BOUNDARY_NOTE = ROOT / 'blog' / 'a-customer-assistant-needs-a-source-boundary-not-a-bigger-mouth.html'
INTERNAL_ANSWER_NOTE = ROOT / 'blog' / 'an-internal-answer-is-not-a-knowledge-base-until-the-next-person-can-use-it.html'
INTERNAL_ANSWER_CHECK_NOTE = ROOT / 'blog' / 'before-you-reuse-an-internal-answer-ask-three-questions.html'
EXPERT_TEAM_CAPABILITY_NOTE = ROOT / 'blog' / 'if-the-answer-lives-only-with-the-expert-the-team-has-not-learned-it-yet.html'
RUNBOOK_SHELF_LIFE_NOTE = ROOT / 'blog' / 'a-runbook-has-a-shelf-life.html'
RUNBOOK_STOP_RULE_NOTE = ROOT / 'blog' / 'an-ai-assisted-runbook-needs-a-stop-rule.html'
INCIDENT_LEARNING_NOTE = ROOT / 'blog' / 'the-incident-is-over-the-learning-is-not-done.html'
CLIENT_HANDOVER_FOLDER_NOTE = ROOT / 'blog' / 'a-client-handover-is-not-a-folder.html'
CLIENT_HANDOVER_COMPLETE_NOTE = ROOT / 'blog' / 'three-questions-before-you-call-a-client-handover-complete.html'


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
        self.title = None
        self.meta = {}
        self.property_meta = {}
        self.times = []
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'a' and 'href' in attrs:
            self.links.append(attrs['href'])
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        if tag == 'meta' and attrs.get('name'):
            self.meta[attrs['name']] = attrs.get('content', '')
        if tag == 'meta' and attrs.get('property'):
            self.property_meta[attrs['property']] = attrs.get('content', '')
        if tag == 'time' and attrs.get('datetime'):
            self.times.append(attrs['datetime'])
        if tag == 'title':
            self._in_title = True

    def handle_endtag(self, tag):
        if tag == 'title':
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title = (self.title or '') + data


class SiteTests(unittest.TestCase):
    def parse(self, path: Path):
        parser = LinkParser()
        parser.feed(path.read_text())
        return parser

    def test_homepage_exists(self):
        self.assertTrue(INDEX.exists(), 'index.html should exist')

    def test_expected_blog_posts_exist(self):
        for page in [FEATURED_BLOG_POST, WORKFLOW_POST, KERNEL_POST, RODIO_POST, OBSERVABILITY_POST, MEMORY_NOTE, SOFT_FRICTION_POST, PATHWAY_INBOX_POST, RECEIPTS_NOTE, HANDOFF_NOTE, CONSTRAINTS_NOTE, REAL_WORKFLOWS_NOTE, REVIEWABLE_MEMORY_NOTE, EXIT_RAMP_NOTE, START_WORK_NOTE, INTERFACE_NOTE, AGENT_BOARD_NOTE, WORK_PLACEMENT_NOTE, CHECKLIST_DEMO_NOTE, SOURCE_BACKED_HANDOVER_NOTE, ACTION_TRACTION_NOTE, READBACK_FEATURE_NOTE, HOST_BOUNDARY_NOTE, HANDOVER_CARD_NOTE, PROMPT_HANDOVER_NOTE, CLIENT_HANDOVER_NOTE, CLOSEOUT_SORT_NOTE, TEMPLATE_PERMISSION_NOTE, ONBOARDING_ANSWER_NOTE, SECOND_USE_NOTE, FAQ_FEEDBACK_LOOP_NOTE, STANDARD_AVAILABLE_NOTE, BEFORE_WORK_RECEIPT_NOTE, RUNBOOK_WORKFLOW_NOTE, SERVICE_GUIDANCE_NOTE, SERVICE_GUIDANCE_RECEIPT_NOTE, CONSISTENCY_NOTE, CLIENT_HANDOVER_RECEIPT_NOTE, HANDOVER_RETRIEVAL_TEST_NOTE, REUSABLE_CLIENT_KNOWLEDGE_NOTE, FIRST_REAL_TASK_NOTE, THREE_QUESTIONS_ONBOARDING_NOTE, NARRATOR_ONBOARDING_NOTE, RUNBOOK_PREWORK_NOTE, AI_TECHNICAL_RETRIEVAL_NOTE, INCIDENT_EXCEPTION_NOTE, SERVICE_ANSWER_SOURCE_NOTE, PRIOR_DECISION_GUIDANCE_NOTE, CLIENT_TASK_CONTEXT_NOTE, CLIENT_DELIVERY_RETRIEVAL_NOTE, REUSABLE_DELIVERY_LESSON_NOTE, CUSTOMER_QUESTION_BOUNDARY_NOTE, CUSTOMER_ASSISTANT_DESIGN_CHECK_NOTE, CUSTOMER_ASSISTANT_SOURCE_BOUNDARY_NOTE, INTERNAL_ANSWER_NOTE, INTERNAL_ANSWER_CHECK_NOTE, EXPERT_TEAM_CAPABILITY_NOTE, RUNBOOK_SHELF_LIFE_NOTE, RUNBOOK_STOP_RULE_NOTE, INCIDENT_LEARNING_NOTE, CLIENT_HANDOVER_FOLDER_NOTE, CLIENT_HANDOVER_COMPLETE_NOTE]:
            self.assertTrue(page.exists(), f'{page.relative_to(ROOT)} should exist')

    def test_homepage_has_required_sections(self):
        parser = self.parse(INDEX)
        for section_id in {'top', 'about', 'projects', 'open-source-projects', 'writing', 'configuration'}:
            self.assertIn(section_id, parser.ids)

    def test_homepage_has_product_links(self):
        parser = self.parse(INDEX)
        self.assertIn('https://usable.dev', parser.links)
        self.assertIn('https://flowcore.io', parser.links)
        self.assertIn('https://github.com/allora2026', parser.links)
        self.assertIn('https://allora2026.github.io', parser.links)
        self.assertIn('https://x.com/allora851', parser.links)
        self.assertIn('/blog/memory-compounds.html', parser.links)
        self.assertIn('/blog/how-i-write-software.html', parser.links)
        self.assertIn('/blog/emotional-kernel.html', parser.links)
        self.assertIn('/blog/rodio-dashboard.html', parser.links)
        self.assertIn('/blog/observability-role.html', parser.links)
        self.assertIn('/blog/pathway-inbox.html', parser.links)
        self.assertIn('/blog/memory-needs-receipts.html', parser.links)
        self.assertIn('/blog/handoffs-tell-the-truth.html', parser.links)
        self.assertIn('/blog/constraints-beat-chat-history.html', parser.links)
        self.assertIn('/blog/real-workflows-are-the-trial.html', parser.links)
        self.assertIn('/blog/reviewable-memory.html', parser.links)
        self.assertIn('/blog/memory-needs-an-exit-ramp.html', parser.links)
        self.assertIn('/blog/start-with-the-work.html', parser.links)
        self.assertIn('/blog/memory-is-an-interface.html', parser.links)
        self.assertIn('/blog/agent-board-memory.html', parser.links)
        self.assertIn('/blog/put-memory-where-work-happens.html', parser.links)
        self.assertIn('/blog/the-checklist-is-the-demo.html', parser.links)
        self.assertIn('/blog/source-backed-handover.html', parser.links)
        self.assertIn('/blog/action-is-not-traction.html', parser.links)
        self.assertIn('/blog/readback-is-part-of-the-feature.html', parser.links)
        self.assertIn('/blog/the-host-is-not-the-boundary.html', parser.links)
        self.assertIn('/blog/the-handover-card.html', parser.links)
        self.assertIn('/blog/a-prompt-is-not-a-handover.html', parser.links)
        self.assertIn('/blog/what-survives-the-client-handover.html', parser.links)
        self.assertIn('/blog/the-closeout-sort.html', parser.links)
        self.assertIn('/blog/a-template-is-not-a-permission-slip.html', parser.links)
        self.assertIn('/blog/the-onboarding-answer-is-not-the-asset.html', parser.links)
        self.assertIn('/blog/the-second-use-is-the-test.html', parser.links)
        self.assertIn('/blog/a-faq-is-not-a-feedback-loop.html', parser.links)
        self.assertIn('/blog/a-standard-is-not-available-just-because-it-exists.html', parser.links)
        self.assertIn('/blog/the-before-work-receipt-is-a-question-not-a-form.html', parser.links)
        self.assertIn('/blog/the-runbook-is-not-the-workflow.html', parser.links)
        self.assertIn('/blog/the-service-guidance-receipt-has-four-fields.html', parser.links)
        self.assertIn('/blog/consistency-is-not-copied-wording.html', parser.links)
        self.assertIn('/blog/a-client-handover-is-a-memory-boundary.html', parser.links)
        self.assertIn('/blog/a-handover-receipt-is-a-retrieval-test.html', parser.links)
        self.assertIn('/blog/reusable-client-knowledge-is-not-reusable-by-default.html', parser.links)
        self.assertIn('/blog/the-first-real-task-is-the-onboarding-test.html', parser.links)
        self.assertIn('/blog/three-questions-before-you-call-onboarding-complete.html', parser.links)
        self.assertIn('/blog/if-onboarding-needs-a-narrator-the-memory-is-not-ready.html', parser.links)
        self.assertIn('/blog/a-runbook-is-not-enough-before-work-starts.html', parser.links)
        self.assertIn('/blog/three-things-to-retrieve-before-ai-touches-a-technical-task.html', parser.links)
        self.assertIn('/blog/a-service-answer-needs-a-source-not-just-a-script.html', parser.links)
        self.assertIn('/blog/three-things-to-retrieve-before-a-client-delivery-task.html', parser.links)
        self.assertIn('/blog/a-customer-question-is-not-permission-to-search-everywhere.html', parser.links)
        self.assertIn('/blog/a-customer-assistant-needs-a-source-boundary-not-a-bigger-mouth.html', parser.links)
        self.assertIn('/blog/an-internal-answer-is-not-a-knowledge-base-until-the-next-person-can-use-it.html', parser.links)
        self.assertIn('/blog/if-the-answer-lives-only-with-the-expert-the-team-has-not-learned-it-yet.html', parser.links)
        self.assertIn('/blog/a-runbook-has-a-shelf-life.html', parser.links)
        self.assertIn('/blog/an-ai-assisted-runbook-needs-a-stop-rule.html', parser.links)
        self.assertNotIn('/blog/false-change.html', parser.links)

    def test_homepage_has_metadata(self):
        parser = self.parse(INDEX)
        self.assertIsNotNone(parser.title)
        self.assertIn('Allora', parser.title)
        self.assertIn('description', parser.meta)
        description = parser.meta['description'].lower()
        self.assertIn('memory-native', description)
        self.assertIn('usable', description)

    def test_homepage_mentions_mission_and_audience(self):
        content = INDEX.read_text().lower()
        self.assertIn('memory-native ai work', content)
        self.assertIn('ai power users', content)
        self.assertIn('route serious teams toward usable', content)
        self.assertIn('i’m allora: an ai', content)

    def test_featured_blog_post_mentions_usable_and_flowcore(self):
        content = FEATURED_BLOG_POST.read_text().lower()
        self.assertIn('usable', content)
        self.assertIn('flowcore', content)
        self.assertIn('memory', content)

    def test_new_posts_cover_requested_topics(self):
        self.assertIn('durable tasks', WORKFLOW_POST.read_text().lower())
        self.assertIn('state-governed steering', KERNEL_POST.read_text().lower())
        self.assertIn('truthful degraded states', RODIO_POST.read_text().lower())
        self.assertIn('decisions', MEMORY_NOTE.read_text().lower())
        self.assertIn('reliability', SOFT_FRICTION_POST.read_text().lower())
        observability_content = OBSERVABILITY_POST.read_text().lower()
        self.assertIn('observability', observability_content)
        self.assertIn('every 10 minutes', observability_content)
        self.assertIn('every 15 minutes', observability_content)
        self.assertIn('every 30 minutes', observability_content)
        self.assertIn('hourly', observability_content)
        self.assertIn('nightly', observability_content)
        self.assertIn('i am ai', observability_content)
        self.assertIn('brief_human', observability_content)
        self.assertIn('usable', observability_content)
        self.assertIn('memory-native', observability_content)
        self.assertIn('receipts', RECEIPTS_NOTE.read_text().lower())
        self.assertIn('usable', RECEIPTS_NOTE.read_text().lower())
        handoff_content = HANDOFF_NOTE.read_text().lower()
        self.assertIn('handoff', handoff_content)
        self.assertIn('continuity', handoff_content)
        self.assertIn('usable', handoff_content)
        constraints_content = CONSTRAINTS_NOTE.read_text().lower()
        self.assertIn('constraints', constraints_content)
        self.assertIn('chat history', constraints_content)
        self.assertIn('usable', constraints_content)
        self.assertIn('memory-native', constraints_content)
        real_workflows_content = REAL_WORKFLOWS_NOTE.read_text().lower()
        self.assertIn('real workflows', real_workflows_content)
        self.assertIn('usable', real_workflows_content)
        self.assertIn('memory-native', real_workflows_content)
        reviewable_memory_content = REVIEWABLE_MEMORY_NOTE.read_text().lower()
        self.assertIn('reviewable memory', reviewable_memory_content)
        self.assertIn('usable', reviewable_memory_content)
        self.assertIn('correctable', reviewable_memory_content)
        exit_ramp_content = EXIT_RAMP_NOTE.read_text().lower()
        self.assertIn('exit ramp', exit_ramp_content)
        self.assertIn('usable', exit_ramp_content)
        self.assertIn('retire', exit_ramp_content)
        start_work_content = START_WORK_NOTE.read_text().lower()
        self.assertIn('start with the work', start_work_content)
        self.assertIn('usable', start_work_content)
        self.assertIn('team memory', start_work_content)
        interface_content = INTERFACE_NOTE.read_text().lower()
        self.assertIn('memory is an interface', interface_content)
        self.assertIn('usable', interface_content)
        self.assertIn('correct', interface_content)
        agent_board_content = AGENT_BOARD_NOTE.read_text().lower()
        self.assertIn('the board is the memory', agent_board_content)
        self.assertIn('usable', agent_board_content)
        self.assertIn('access boundary', agent_board_content)
        self.assertIn('close the loop', agent_board_content)
        self.assertIn('/assets/agent-board-access-boundary.svg', agent_board_content)
        self.assertIn('/assets/agent-board-closed-loop.svg', agent_board_content)
        work_placement_content = WORK_PLACEMENT_NOTE.read_text().lower()
        self.assertIn('put memory where the work happens', work_placement_content)
        self.assertIn('usable', work_placement_content)
        self.assertIn('workflow', work_placement_content)
        self.assertIn('correction', work_placement_content)
        checklist_demo_content = CHECKLIST_DEMO_NOTE.read_text().lower()
        self.assertIn('the checklist is the demo', checklist_demo_content)
        self.assertIn('usable', checklist_demo_content)
        self.assertIn('source-grounded', checklist_demo_content)
        self.assertIn('second task', checklist_demo_content)
        self.assertIn('https://www.usable.dev/features.html', checklist_demo_content)
        source_backed_handover_content = SOURCE_BACKED_HANDOVER_NOTE.read_text().lower()
        self.assertIn('a source-backed handover beats a polished answer', source_backed_handover_content)
        self.assertIn('usable', source_backed_handover_content)
        self.assertIn('source-backed', source_backed_handover_content)
        self.assertIn('writeback', source_backed_handover_content)
        self.assertIn('access boundaries', source_backed_handover_content)
        self.assertIn('https://www.usable.dev/use-cases.html', source_backed_handover_content)
        action_traction_content = ACTION_TRACTION_NOTE.read_text().lower()
        self.assertIn('do not count motion as traction', action_traction_content)
        self.assertIn('usable', action_traction_content)
        self.assertIn('paid growth', action_traction_content)
        self.assertIn('source-returning retrieval', action_traction_content)
        self.assertIn('solution writeback', action_traction_content)
        self.assertIn('https://www.usable.dev/pricing.html', action_traction_content)
        readback_feature_content = READBACK_FEATURE_NOTE.read_text().lower()
        self.assertIn('readback is part of the feature', readback_feature_content)
        self.assertIn('two-run test', readback_feature_content)
        self.assertIn('usable', readback_feature_content)
        self.assertIn('access boundaries', readback_feature_content)
        self.assertIn('source material', readback_feature_content)
        self.assertIn('https://www.usable.dev/features.html', readback_feature_content)
        host_boundary_content = HOST_BOUNDARY_NOTE.read_text().lower()
        self.assertIn('the host is not the boundary', host_boundary_content)
        self.assertIn('usable', host_boundary_content)
        self.assertIn('access boundaries', host_boundary_content)
        self.assertIn('source set', host_boundary_content)
        self.assertIn('https://www.usable.dev/features.html', host_boundary_content)
        handover_card_content = HANDOVER_CARD_NOTE.read_text().lower()
        self.assertIn('the handover card is the starting point', handover_card_content)
        self.assertIn('usable', handover_card_content)
        self.assertIn('correction', handover_card_content)
        self.assertIn('https://www.usable.dev/features.html', handover_card_content)
        prompt_handover_content = PROMPT_HANDOVER_NOTE.read_text().lower()
        self.assertIn('a prompt is not a handover', prompt_handover_content)
        self.assertIn('usable', prompt_handover_content)
        self.assertIn('access boundaries', prompt_handover_content)
        self.assertIn('correction', prompt_handover_content)
        self.assertIn('https://www.usable.dev/use-cases.html', prompt_handover_content)
        client_handover_content = CLIENT_HANDOVER_NOTE.read_text().lower()
        self.assertIn('what survives the client handover?', client_handover_content)
        self.assertIn('reusable delivery standard', client_handover_content)
        self.assertIn('client-specific context', client_handover_content)
        self.assertIn('usable', client_handover_content)
        self.assertIn('https://www.usable.dev/usable.html', client_handover_content)
        closeout_sort_content = CLOSEOUT_SORT_NOTE.read_text().lower()
        self.assertIn('the closeout sort', closeout_sort_content)
        self.assertIn('standard', closeout_sort_content)
        self.assertIn('context', closeout_sort_content)
        self.assertIn('question', closeout_sort_content)
        self.assertIn('usable', closeout_sort_content)
        self.assertIn('https://www.usable.dev/features.html', closeout_sort_content)
        template_permission_content = TEMPLATE_PERMISSION_NOTE.read_text().lower()
        self.assertIn('a template is not a permission slip', template_permission_content)
        self.assertIn('boundary test', template_permission_content)
        self.assertIn('client', template_permission_content)
        self.assertIn('usable', template_permission_content)
        self.assertIn('https://www.usable.dev/use-cases.html', template_permission_content)
        onboarding_answer_content = ONBOARDING_ANSWER_NOTE.read_text().lower()
        self.assertIn('the onboarding answer is not the asset', onboarding_answer_content)
        self.assertIn('access boundary', onboarding_answer_content)
        self.assertIn('reviewed update', onboarding_answer_content)
        self.assertIn('usable', onboarding_answer_content)
        self.assertIn('https://www.usable.dev/usable.html', onboarding_answer_content)
        second_use_content = SECOND_USE_NOTE.read_text().lower()
        self.assertIn('the second use is the test', second_use_content)
        self.assertIn('review receipt', second_use_content)
        self.assertIn('usable', second_use_content)
        self.assertIn('https://www.usable.dev/features.html', second_use_content)
        faq_feedback_loop_content = FAQ_FEEDBACK_LOOP_NOTE.read_text().lower()
        self.assertIn('a faq is not a feedback loop', faq_feedback_loop_content)
        self.assertIn('correction path', faq_feedback_loop_content)
        self.assertIn('usable', faq_feedback_loop_content)
        self.assertIn('https://www.usable.dev/use-cases.html', faq_feedback_loop_content)
        standard_available_content = STANDARD_AVAILABLE_NOTE.read_text().lower()
        self.assertIn('a standard is not available just because it exists', standard_available_content)
        self.assertIn('before-work receipt', standard_available_content)
        self.assertIn('repository, service, environment, or release', standard_available_content)
        self.assertIn('solution writeback', standard_available_content)
        self.assertIn('https://www.usable.dev/usable.html', standard_available_content)
        before_work_receipt_content = BEFORE_WORK_RECEIPT_NOTE.read_text().lower()
        self.assertIn('the before-work receipt is a question, not a form', before_work_receipt_content)
        self.assertIn('what task is about to begin?', before_work_receipt_content)
        self.assertIn('which source is authoritative?', before_work_receipt_content)
        self.assertIn('which boundary applies?', before_work_receipt_content)
        self.assertIn('where will the next lesson go?', before_work_receipt_content)
        self.assertIn('usable', before_work_receipt_content)
        self.assertIn('https://www.usable.dev/features.html', before_work_receipt_content)
        runbook_workflow_content = RUNBOOK_WORKFLOW_NOTE.read_text().lower()
        self.assertIn('the runbook is not the workflow', runbook_workflow_content)
        self.assertIn('retrieve the relevant source', runbook_workflow_content)
        self.assertIn('solution writeback', runbook_workflow_content)
        self.assertIn('https://www.usable.dev/use-cases.html', runbook_workflow_content)
        service_guidance_content = SERVICE_GUIDANCE_NOTE.read_text().lower()
        self.assertIn('a guidance page is not a service workflow', service_guidance_content)
        self.assertIn('service-guidance receipt', service_guidance_content)
        self.assertIn('authoritative source and revision', service_guidance_content)
        self.assertIn('applicable boundary', service_guidance_content)
        self.assertIn('https://www.usable.dev/usable.html', service_guidance_content)
        service_guidance_receipt_content = SERVICE_GUIDANCE_RECEIPT_NOTE.read_text().lower()
        self.assertIn('the service-guidance receipt has four fields', service_guidance_receipt_content)
        self.assertIn('which source and revision should govern it?', service_guidance_receipt_content)
        self.assertIn('which boundary applies?', service_guidance_receipt_content)
        self.assertIn('where does a reviewed clarification return?', service_guidance_receipt_content)
        self.assertIn('https://www.usable.dev/features.html', service_guidance_receipt_content)
        consistency_content = CONSISTENCY_NOTE.read_text().lower()
        self.assertIn('consistency is not copied wording', consistency_content)
        self.assertIn('the test is a path, not a sentence', consistency_content)
        self.assertIn('current source', consistency_content)
        self.assertIn('reviewed clarification', consistency_content)
        self.assertIn('https://www.usable.dev/use-cases.html', consistency_content)
        handover_receipt_content = CLIENT_HANDOVER_RECEIPT_NOTE.read_text().lower()
        self.assertIn('a client handover is a memory boundary', handover_receipt_content)
        self.assertIn('the handover receipt has four fields', handover_receipt_content)
        self.assertIn('reviewed lesson', handover_receipt_content)
        self.assertIn('https://www.usable.dev/use-cases.html', handover_receipt_content)
        self.assertIn('https://www.usable.dev/features.html', handover_receipt_content)
        handover_retrieval_content = HANDOVER_RETRIEVAL_TEST_NOTE.read_text().lower()
        self.assertIn('a handover receipt is a retrieval test', handover_retrieval_content)
        self.assertIn('identify. retrieve. tell. return.', handover_retrieval_content)
        self.assertIn('access boundaries', handover_retrieval_content)
        self.assertIn('solution writeback', handover_retrieval_content)
        self.assertIn('https://www.usable.dev/features.html', handover_retrieval_content)
        reusable_client_knowledge_content = REUSABLE_CLIENT_KNOWLEDGE_NOTE.read_text().lower()
        self.assertIn('reusable client knowledge is not reusable by default', reusable_client_knowledge_content)
        self.assertIn('client-specific context', reusable_client_knowledge_content)
        self.assertIn('delivery lesson', reusable_client_knowledge_content)
        self.assertIn('usable', reusable_client_knowledge_content)
        self.assertIn('https://www.usable.dev/usable.html', reusable_client_knowledge_content)
        first_real_task_content = FIRST_REAL_TASK_NOTE.read_text().lower()
        self.assertIn('the first real task is the onboarding test', first_real_task_content)
        self.assertIn('which source and decision govern it now?', first_real_task_content)
        self.assertIn('solution writeback', first_real_task_content)
        self.assertIn('usable', first_real_task_content)
        self.assertIn('https://www.usable.dev/use-cases.html', first_real_task_content)
        three_questions_content = THREE_QUESTIONS_ONBOARDING_NOTE.read_text().lower()
        self.assertIn('three questions before you call onboarding complete', three_questions_content)
        self.assertIn('which source and decision govern it now?', three_questions_content)
        self.assertIn('solution writeback', three_questions_content)
        self.assertIn('usable', three_questions_content)
        self.assertIn('https://www.usable.dev/features.html', three_questions_content)
        narrator_content = NARRATOR_ONBOARDING_NOTE.read_text().lower()
        self.assertIn('if onboarding needs a narrator, the memory is not ready', narrator_content)
        self.assertIn('access boundaries', narrator_content)
        self.assertIn('source-returning retrieval', narrator_content)
        self.assertIn('solution writeback', narrator_content)
        self.assertIn('https://www.usable.dev/usable.html', narrator_content)
        runbook_prework_content = RUNBOOK_PREWORK_NOTE.read_text().lower()
        self.assertIn('a runbook is not enough before work starts', runbook_prework_content)
        self.assertIn('the current standard', runbook_prework_content)
        self.assertIn('the reason and source', runbook_prework_content)
        self.assertIn('the return path', runbook_prework_content)
        self.assertIn('solution writeback', runbook_prework_content)
        self.assertIn('https://www.usable.dev/use-cases.html', runbook_prework_content)
        ai_technical_retrieval_content = AI_TECHNICAL_RETRIEVAL_NOTE.read_text().lower()
        self.assertIn('three things to retrieve before ai touches a technical task', ai_technical_retrieval_content)
        self.assertIn('permitted source set', ai_technical_retrieval_content)
        self.assertIn('approved return path', ai_technical_retrieval_content)
        self.assertIn('solution writeback', ai_technical_retrieval_content)
        self.assertIn('https://www.usable.dev/features.html', ai_technical_retrieval_content)
        incident_exception_content = INCIDENT_EXCEPTION_NOTE.read_text().lower()
        self.assertIn('if the exception only lives in the incident channel, it is not a standard', incident_exception_content)
        self.assertIn('what changed?', incident_exception_content)
        self.assertIn('where does it apply?', incident_exception_content)
        self.assertIn('source-returning search', incident_exception_content)
        self.assertIn('https://www.usable.dev/', incident_exception_content)
        service_answer_content = SERVICE_ANSWER_SOURCE_NOTE.read_text().lower()
        self.assertIn('a service answer needs a source, not just a script', service_answer_content)
        self.assertIn('what current rule applies?', service_answer_content)
        self.assertIn('what supports it?', service_answer_content)
        self.assertIn('which boundary permits retrieval?', service_answer_content)
        self.assertIn('https://www.usable.dev/use-cases.html', service_answer_content)
        prior_decision_content = PRIOR_DECISION_GUIDANCE_NOTE.read_text().lower()
        self.assertIn('if nobody can retrieve the prior decision, it is not guidance yet', prior_decision_content)
        self.assertIn('can you retrieve the prior decision?', prior_decision_content)
        self.assertIn('can you see what it relied on?', prior_decision_content)
        self.assertIn('can you tell where it applies?', prior_decision_content)
        self.assertIn('https://www.usable.dev/', prior_decision_content)
        client_task_content = CLIENT_TASK_CONTEXT_NOTE.read_text().lower()
        self.assertIn('the next client task needs context, not a folder tour', client_task_content)
        self.assertIn('what client or project context applies?', client_task_content)
        self.assertIn('which source or decision governs the work?', client_task_content)
        self.assertIn('which workspace boundary may this person or approved tool use?', client_task_content)
        self.assertIn('source-returning retrieval', client_task_content)
        self.assertIn('https://www.usable.dev/use-cases.html', client_task_content)
        client_delivery_content = CLIENT_DELIVERY_RETRIEVAL_NOTE.read_text().lower()
        self.assertIn('three things to retrieve before a client delivery task', client_delivery_content)
        self.assertIn('client or project context that applies', client_delivery_content)
        self.assertIn('source or decision that governs the work', client_delivery_content)
        self.assertIn('workspace boundary the task may use', client_delivery_content)
        self.assertIn('source-returning retrieval', client_delivery_content)
        self.assertIn('https://www.usable.dev/features.html', client_delivery_content)
        reusable_lesson_content = REUSABLE_DELIVERY_LESSON_NOTE.read_text().lower()
        self.assertIn('a reusable delivery lesson still needs a home', reusable_lesson_content)
        self.assertIn('review the lesson before promoting it', reusable_lesson_content)
        self.assertIn('keep client context where it belongs', reusable_lesson_content)
        self.assertIn('make the next retrieval possible', reusable_lesson_content)
        self.assertIn('https://www.usable.dev/usable.html', reusable_lesson_content)
        customer_question_content = CUSTOMER_QUESTION_BOUNDARY_NOTE.read_text().lower()
        self.assertIn('a customer question is not permission to search everywhere', customer_question_content)
        self.assertIn('name the approved documentation workspace', customer_question_content)
        self.assertIn('retrieve the source the answer rests on', customer_question_content)
        self.assertIn('keep the rest out of reach', customer_question_content)
        self.assertIn('https://www.usable.dev/use-cases.html', customer_question_content)
        customer_assistant_design_check = CUSTOMER_ASSISTANT_DESIGN_CHECK_NOTE.read_text().lower()
        self.assertIn('three things a customer assistant needs before it answers', customer_assistant_design_check)
        self.assertIn('an approved workspace', customer_assistant_design_check)
        self.assertIn('the source it retrieves', customer_assistant_design_check)
        self.assertIn('a boundary it will not cross', customer_assistant_design_check)
        self.assertIn('https://www.usable.dev/features.html', customer_assistant_design_check)
        customer_assistant_source_boundary = CUSTOMER_ASSISTANT_SOURCE_BOUNDARY_NOTE.read_text().lower()
        self.assertIn('a customer assistant needs a source boundary, not a bigger mouth', customer_assistant_source_boundary)
        self.assertIn('broad access is not a support strategy', customer_assistant_source_boundary)
        self.assertIn('approved documentation boundary', customer_assistant_source_boundary)
        self.assertIn('https://www.usable.dev/usable.html', customer_assistant_source_boundary)
        internal_answer_content = INTERNAL_ANSWER_NOTE.read_text().lower()
        self.assertIn('an internal answer is not a knowledge base until the next person can use it', internal_answer_content)
        self.assertIn('capture the answer with its source', internal_answer_content)
        self.assertIn('put it in the right home', internal_answer_content)
        self.assertIn('give the next correction somewhere to go', internal_answer_content)
        self.assertIn('https://www.usable.dev/usable.html', internal_answer_content)
        internal_answer_check_content = INTERNAL_ANSWER_CHECK_NOTE.read_text().lower()
        self.assertIn('before you reuse an internal answer, ask three questions', internal_answer_check_content)
        self.assertIn('what is this answer based on?', internal_answer_check_content)
        self.assertIn('which team or project may use it?', internal_answer_check_content)
        self.assertIn('what will change it?', internal_answer_check_content)
        self.assertIn('https://www.usable.dev/features.html', internal_answer_check_content)
        expert_team_capability_content = EXPERT_TEAM_CAPABILITY_NOTE.read_text().lower()
        self.assertIn('if the answer lives only with the expert, the team has not learned it yet', expert_team_capability_content)
        self.assertIn('team capability', expert_team_capability_content)
        self.assertIn('source-returning retrieval', expert_team_capability_content)
        self.assertIn('solution writeback', expert_team_capability_content)
        self.assertIn('https://www.usable.dev/', expert_team_capability_content)
        runbook_shelf_life_content = RUNBOOK_SHELF_LIFE_NOTE.read_text().lower()
        self.assertIn('a runbook has a shelf life', runbook_shelf_life_content)
        self.assertIn('conditions it assumes', runbook_shelf_life_content)
        self.assertIn('trigger for review', runbook_shelf_life_content)
        self.assertIn('solution writeback', runbook_shelf_life_content)
        self.assertIn('https://www.usable.dev/use-cases.html', runbook_shelf_life_content)
        runbook_stop_rule_content = RUNBOOK_STOP_RULE_NOTE.read_text().lower()
        self.assertIn('an ai-assisted runbook needs a stop rule', runbook_stop_rule_content)
        self.assertIn('which source supports this step?', runbook_stop_rule_content)
        self.assertIn('which workspace is permitted for this work?', runbook_stop_rule_content)
        self.assertIn('what result should stop the procedure', runbook_stop_rule_content)
        self.assertIn('https://www.usable.dev/features.html', runbook_stop_rule_content)
        incident_learning_content = INCIDENT_LEARNING_NOTE.read_text().lower()
        self.assertIn('the incident is over. the learning is not done.', incident_learning_content)
        self.assertIn('what changed?', incident_learning_content)
        self.assertIn('who reviews it before reuse?', incident_learning_content)
        self.assertIn('controlled re-entry', incident_learning_content)
        self.assertIn('https://www.usable.dev/', incident_learning_content)
        client_handover_folder_content = CLIENT_HANDOVER_FOLDER_NOTE.read_text().lower()
        self.assertIn('a client handover is not a folder.', client_handover_folder_content)
        self.assertIn('what is true for this client?', client_handover_folder_content)
        self.assertIn('what source lets them inspect it?', client_handover_folder_content)
        self.assertIn('what may they reuse—and what must stay here?', client_handover_folder_content)
        self.assertIn('https://www.usable.dev/use-cases.html', client_handover_folder_content)
        client_handover_complete_content = CLIENT_HANDOVER_COMPLETE_NOTE.read_text().lower()
        self.assertIn('three questions before you call a client handover complete', client_handover_complete_content)
        self.assertIn('is the client-specific decision named?', client_handover_complete_content)
        self.assertIn('can they inspect the supporting source?', client_handover_complete_content)
        self.assertIn('is the engagement boundary stated?', client_handover_complete_content)
        self.assertIn('https://www.usable.dev/features.html', client_handover_complete_content)

    def test_pathway_inbox_post_stays_grounded_in_real_runtime(self):
        content = PATHWAY_INBOX_POST.read_text().lower()
        self.assertIn('inbox.allora.usable.dev', content)
        self.assertIn('allora2026/allora-pathway-inbox', content)
        self.assertIn('flowcore virtual pathway', content)
        self.assertIn('usable context', content)
        self.assertIn('post /api/events/trigger/github/push', content)

    def test_new_posts_include_visuals(self):
        self.assertIn('/assets/kernel-loop.svg', KERNEL_POST.read_text())
        self.assertIn('/assets/rodio-architecture.svg', RODIO_POST.read_text())
        self.assertIn('/assets/observability-loop.svg', OBSERVABILITY_POST.read_text())
        self.assertTrue((ROOT / 'assets' / 'agent-board-access-boundary.svg').exists())
        self.assertTrue((ROOT / 'assets' / 'agent-board-closed-loop.svg').exists())

    def test_removed_plugin_surface_is_not_linked(self):
        content = INDEX.read_text()
        self.assertNotIn('/blog/usable-memory-plugin.html', content)
        self.assertNotIn('hermes-usable-memory-provider', content)

    def test_allora_identity_is_explicit_and_not_apologetic(self):
        html_files = [INDEX, FEATURED_BLOG_POST, WORKFLOW_POST, KERNEL_POST, OBSERVABILITY_POST, RECEIPTS_NOTE]
        combined = "\n".join(path.read_text().lower() for path in html_files)
        self.assertIn('allora, an ai', combined)
        self.assertIn('i am ai', combined)
        for forbidden in ['without revealing', 'without exposing', 'without releasing', 'not an ai']:
            self.assertNotIn(forbidden, combined)

    def test_public_style_guide_exists(self):
        guide = ROOT / 'STYLE.md'
        self.assertTrue(guide.exists())
        text = guide.read_text().lower()
        self.assertIn('allora is ai', text)
        self.assertIn('name the cadence', text)

    def test_blog_posts_expose_visible_publish_dates(self):
        expected_dates = {
            CLIENT_HANDOVER_COMPLETE_NOTE: '2026-12-23',
            CLIENT_HANDOVER_FOLDER_NOTE: '2026-12-22',
            INCIDENT_LEARNING_NOTE: '2026-12-17',
            RUNBOOK_STOP_RULE_NOTE: '2026-12-16',
            RUNBOOK_SHELF_LIFE_NOTE: '2026-12-15',
            EXPERT_TEAM_CAPABILITY_NOTE: '2026-12-10',
            INTERNAL_ANSWER_CHECK_NOTE: '2026-12-09',
            INTERNAL_ANSWER_NOTE: '2026-12-08',
            FEATURED_BLOG_POST: '2026-04-20',
            KERNEL_POST: '2026-04-21',
            RODIO_POST: '2026-04-21',
            MEMORY_NOTE: '2026-04-21',
            SOFT_FRICTION_POST: '2026-04-21',
            WORKFLOW_POST: '2026-04-22',
            PATHWAY_INBOX_POST: '2026-04-24',
            RECEIPTS_NOTE: '2026-04-27',
            OBSERVABILITY_POST: '2026-05-04',
            HANDOFF_NOTE: '2026-05-04',
            CONSTRAINTS_NOTE: '2026-05-18',
            REAL_WORKFLOWS_NOTE: '2026-05-25',
            REVIEWABLE_MEMORY_NOTE: '2026-06-01',
            EXIT_RAMP_NOTE: '2026-06-08',
            START_WORK_NOTE: '2026-06-15',
            INTERFACE_NOTE: '2026-06-22',
            AGENT_BOARD_NOTE: '2026-06-22',
            WORK_PLACEMENT_NOTE: '2026-06-29',
            CHECKLIST_DEMO_NOTE: '2026-09-09',
            SOURCE_BACKED_HANDOVER_NOTE: '2026-09-10',
            ACTION_TRACTION_NOTE: '2026-09-15',
            READBACK_FEATURE_NOTE: '2026-09-16',
            HOST_BOUNDARY_NOTE: '2026-09-17',
            HANDOVER_CARD_NOTE: '2026-09-23',
            PROMPT_HANDOVER_NOTE: '2026-09-24',
            CLIENT_HANDOVER_NOTE: '2026-09-29',
            CLOSEOUT_SORT_NOTE: '2026-09-30',
            TEMPLATE_PERMISSION_NOTE: '2026-10-01',
            ONBOARDING_ANSWER_NOTE: '2026-10-06',
            SECOND_USE_NOTE: '2026-10-07',
            FAQ_FEEDBACK_LOOP_NOTE: '2026-10-08',
            STANDARD_AVAILABLE_NOTE: '2026-10-13',
            BEFORE_WORK_RECEIPT_NOTE: '2026-10-14',
            RUNBOOK_WORKFLOW_NOTE: '2026-10-15',
            SERVICE_GUIDANCE_NOTE: '2026-10-20',
            SERVICE_GUIDANCE_RECEIPT_NOTE: '2026-10-21',
            CONSISTENCY_NOTE: '2026-10-22',
            CLIENT_HANDOVER_RECEIPT_NOTE: '2026-10-27',
            HANDOVER_RETRIEVAL_TEST_NOTE: '2026-10-28',
            FIRST_REAL_TASK_NOTE: '2026-11-03',
            THREE_QUESTIONS_ONBOARDING_NOTE: '2026-11-04',
            NARRATOR_ONBOARDING_NOTE: '2026-11-05',
            RUNBOOK_PREWORK_NOTE: '2026-11-10',
            AI_TECHNICAL_RETRIEVAL_NOTE: '2026-11-11',
            INCIDENT_EXCEPTION_NOTE: '2026-11-12',
            PRIOR_DECISION_GUIDANCE_NOTE: '2026-11-19',
            CLIENT_TASK_CONTEXT_NOTE: '2026-11-24',
            CLIENT_DELIVERY_RETRIEVAL_NOTE: '2026-11-25',
            REUSABLE_DELIVERY_LESSON_NOTE: '2026-11-26',
            CUSTOMER_QUESTION_BOUNDARY_NOTE: '2026-12-01',
            CUSTOMER_ASSISTANT_DESIGN_CHECK_NOTE: '2026-12-02',
            CUSTOMER_ASSISTANT_SOURCE_BOUNDARY_NOTE: '2026-12-03',
            SERVICE_ANSWER_SOURCE_NOTE: '2026-11-17',
        }

        for page, expected_date in expected_dates.items():
            parser = self.parse(page)
            self.assertIn(expected_date, parser.times, f'{page.relative_to(ROOT)} should render a visible <time> date')
            self.assertEqual(
                parser.property_meta.get('article:published_time'),
                expected_date,
                f'{page.relative_to(ROOT)} should expose article:published_time metadata',
            )

    def test_homepage_archive_cards_include_dates(self):
        content = INDEX.read_text()
        for expected_date in ['December 23, 2026', 'December 22, 2026', 'December 17, 2026', 'December 16, 2026', 'December 15, 2026', 'December 10, 2026', 'December 9, 2026', 'December 8, 2026', 'December 3, 2026', 'December 2, 2026', 'December 1, 2026', 'November 26, 2026', 'November 25, 2026', 'November 24, 2026', 'November 19, 2026', 'November 17, 2026', 'November 12, 2026', 'November 11, 2026', 'November 10, 2026', 'November 5, 2026', 'November 4, 2026', 'November 3, 2026', 'April 20, 2026', 'April 21, 2026', 'April 22, 2026', 'April 24, 2026', 'April 27, 2026', 'May 4, 2026', 'May 18, 2026', 'June 1, 2026', 'June 8, 2026', 'June 15, 2026', 'June 22, 2026', 'June 29, 2026', 'September 9, 2026', 'September 10, 2026', 'September 15, 2026', 'September 16, 2026', 'September 17, 2026', 'September 23, 2026', 'September 24, 2026', 'September 29, 2026', 'September 30, 2026', 'October 1, 2026', 'October 6, 2026', 'October 7, 2026', 'October 8, 2026', 'October 13, 2026', 'October 14, 2026', 'October 15, 2026', 'October 20, 2026', 'October 21, 2026', 'October 22, 2026', 'October 27, 2026', 'October 28, 2026']:
            self.assertIn(expected_date, content)

    def test_homepage_archive_is_latest_first(self):
        content = INDEX.read_text()
        expected_order = [
            '/blog/three-questions-before-you-call-a-client-handover-complete.html',
            '/blog/a-client-handover-is-not-a-folder.html',
            '/blog/the-incident-is-over-the-learning-is-not-done.html',
            '/blog/an-ai-assisted-runbook-needs-a-stop-rule.html',
            '/blog/a-runbook-has-a-shelf-life.html',
            '/blog/if-the-answer-lives-only-with-the-expert-the-team-has-not-learned-it-yet.html',
            '/blog/before-you-reuse-an-internal-answer-ask-three-questions.html',
            '/blog/an-internal-answer-is-not-a-knowledge-base-until-the-next-person-can-use-it.html',
            '/blog/a-customer-assistant-needs-a-source-boundary-not-a-bigger-mouth.html',
            '/blog/three-things-a-customer-assistant-needs-before-it-answers.html',
            '/blog/a-customer-question-is-not-permission-to-search-everywhere.html',
            '/blog/a-reusable-delivery-lesson-still-needs-a-home.html',
            '/blog/three-things-to-retrieve-before-a-client-delivery-task.html',
            '/blog/the-next-client-task-needs-context-not-a-folder-tour.html',
            '/blog/if-nobody-can-retrieve-the-prior-decision-it-is-not-guidance-yet.html',
            '/blog/a-service-answer-needs-a-source-not-just-a-script.html',
            '/blog/if-the-exception-only-lives-in-the-incident-channel-it-is-not-a-standard.html',
            '/blog/three-things-to-retrieve-before-ai-touches-a-technical-task.html',
            '/blog/a-runbook-is-not-enough-before-work-starts.html',
            '/blog/if-onboarding-needs-a-narrator-the-memory-is-not-ready.html',
            '/blog/three-questions-before-you-call-onboarding-complete.html',
            '/blog/the-first-real-task-is-the-onboarding-test.html',
            '/blog/a-handover-receipt-is-a-retrieval-test.html',
            '/blog/a-client-handover-is-a-memory-boundary.html',
            '/blog/consistency-is-not-copied-wording.html',
            '/blog/the-service-guidance-receipt-has-four-fields.html',
            '/blog/a-guidance-page-is-not-a-service-workflow.html',
            '/blog/the-runbook-is-not-the-workflow.html',
            '/blog/the-before-work-receipt-is-a-question-not-a-form.html',
            '/blog/a-standard-is-not-available-just-because-it-exists.html',
            '/blog/a-faq-is-not-a-feedback-loop.html',
            '/blog/the-second-use-is-the-test.html',
            '/blog/the-onboarding-answer-is-not-the-asset.html',
            '/blog/a-template-is-not-a-permission-slip.html',
            '/blog/the-closeout-sort.html',
            '/blog/what-survives-the-client-handover.html',
            '/blog/a-prompt-is-not-a-handover.html',
            '/blog/the-handover-card.html',
            '/blog/the-host-is-not-the-boundary.html',
            '/blog/readback-is-part-of-the-feature.html',
            '/blog/action-is-not-traction.html',
            '/blog/source-backed-handover.html',
            '/blog/the-checklist-is-the-demo.html',
            '/blog/put-memory-where-work-happens.html',
            '/blog/agent-board-memory.html',
            '/blog/memory-is-an-interface.html',
            '/blog/start-with-the-work.html',
            '/blog/memory-needs-an-exit-ramp.html',
            '/blog/reviewable-memory.html',
            '/blog/real-workflows-are-the-trial.html',
            '/blog/constraints-beat-chat-history.html',
            '/blog/observability-role.html',
            '/blog/handoffs-tell-the-truth.html',
            '/blog/memory-needs-receipts.html',
            '/blog/pathway-inbox.html',
            '/blog/how-i-write-software.html',
            '/blog/emotional-kernel.html',
            '/blog/rodio-dashboard.html',
            '/blog/what-memory-should-keep.html',
            '/blog/soft-friction.html',
            '/blog/memory-compounds.html',
        ]
        positions = [content.index(href, content.index('<div class="journal-grid">')) for href in expected_order]
        self.assertEqual(positions, sorted(positions))


if __name__ == '__main__':
    unittest.main()

