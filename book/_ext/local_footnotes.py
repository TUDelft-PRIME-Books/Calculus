# Local footnotes: footnotes with rich (Markdown) content that are rendered at
# the bottom of the enclosing admonition (or of the page if there is none),
# labelled a, b, c, ... per scope.
#
# Usage (MyST):
#
#   ::::{admonition} Title
#   A statement{local-fn}`source1` with a footnote.
#
#   :::{local-fn-def} source1
#   Full Markdown works here, including [links](https://example.org) and *italics*.
#   :::
#   ::::
#
# - {local-fn}`label` places a reference; the same label can be used repeatedly.
# - {local-fn-def} label defines the content; it can be placed anywhere on the same
#   page and is removed from its original position.
# - An undefined label gives a build warning and renders nothing.
from docutils import nodes
from sphinx.transforms.post_transforms import SphinxPostTransform
from sphinx.util import logging
from sphinx.util.docutils import SphinxDirective, SphinxRole

logger = logging.getLogger(__name__)


class local_fn_ref(nodes.Inline, nodes.Element):
    pass


class local_fn_def(nodes.General, nodes.Element):
    pass


class LocalFootnoteRole(SphinxRole):
    def run(self):
        return [local_fn_ref(label=self.text.strip())], []


class LocalFootnoteDefDirective(SphinxDirective):
    required_arguments = 1
    has_content = True

    def run(self):
        label = self.arguments[0].strip()
        node = local_fn_def(label=label)
        self.state.nested_parse(self.content, self.content_offset, node)
        return [node]


class LocalFootnoteTransform(SphinxPostTransform):
    # Run after Sphinx's FootnoteResolver (priority 200)
    default_priority = 250

    def run(self):
        # 1. Collect and detach all {local-fn-def} blocks by label
        defs_by_label = {}
        for def_node in list(self.document.findall(local_fn_def)):
            defs_by_label[def_node["label"]] = def_node
            def_node.parent.remove(def_node)

        # 2. Group {local-fn} references by their enclosing admonition (or document)
        scoped_refs = {}
        for ref_node in list(self.document.findall(local_fn_ref)):
            scope = self._find_enclosing_admonition(ref_node) or self.document
            scoped_refs.setdefault(scope, []).append(ref_node)

        # 3. Render footnotes at the bottom of each admonition with a, b, c... labels
        for scope_idx, (scope, ref_nodes) in enumerate(scoped_refs.items(), start=1):
            footer_wrapper = nodes.container(classes=["local-footnotes-block"])
            footer_wrapper += nodes.transition()

            rendered_in_scope = {}

            for ref_node in ref_nodes:
                label = ref_node["label"]
                def_node = defs_by_label.get(label)
                if not def_node:
                    logger.warning(
                        "undefined local footnote label: %s",
                        label,
                        location=ref_node,
                    )
                    ref_node.replace_self(nodes.Text(""))
                    continue

                if label not in rendered_in_scope:
                    note_idx = len(rendered_in_scope) + 1
                    alpha_label = self._to_alpha_label(note_idx)
                    fn_id = f"local-fn-{scope_idx}-{alpha_label}"
                    base_ref_id = f"local-fnref-{scope_idx}-{alpha_label}"

                    fn_node = nodes.footnote(
                        ids=[fn_id],
                        backrefs=[],
                        classes=["footnote"],
                    )
                    fn_node += nodes.label("", alpha_label)
                    # Node.deepcopy() skips .parent; copy.deepcopy would clone the whole doctree
                    for child in def_node.children:
                        fn_node += child.deepcopy()

                    footer_wrapper += fn_node
                    rendered_in_scope[label] = [alpha_label, fn_id, base_ref_id, fn_node, 0]

                entry = rendered_in_scope[label]
                entry[4] += 1
                alpha_label, fn_id, base_ref_id, fn_node, count = entry
                ref_id = base_ref_id if count == 1 else f"{base_ref_id}-{count}"
                fn_node["backrefs"].append(ref_id)

                fn_ref = nodes.footnote_reference(
                    ids=[ref_id],
                    refid=fn_id,
                    classes=["footnote-reference"],
                )
                fn_ref += nodes.Text(alpha_label)
                ref_node.replace_self(fn_ref)

            if rendered_in_scope:
                scope += footer_wrapper

    def _to_alpha_label(self, n):
        """Convert 1 -> 'a', 2 -> 'b', ..., 26 -> 'z', 27 -> 'aa'."""
        result = []
        while n > 0:
            n, remainder = divmod(n - 1, 26)
            result.append(chr(ord("a") + remainder))
        return "".join(reversed(result))

    def _find_enclosing_admonition(self, node):
        parent = node.parent
        while parent is not None:
            if isinstance(parent, nodes.admonition):
                return parent
            parent = parent.parent
        return None


def setup(app):
    app.add_role("local-fn", LocalFootnoteRole())
    app.add_directive("local-fn-def", LocalFootnoteDefDirective)
    app.add_post_transform(LocalFootnoteTransform)
    return {"version": "0.1", "parallel_read_safe": True}
