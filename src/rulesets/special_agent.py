#!/usr/bin/env python3

from cmk.rulesets.v1.form_specs import Dictionary, DictElement, String, Integer, DefaultValue, Password
from cmk.rulesets.v1.rule_specs import Topic, Help, Title, ActiveCheck

def _formspec():
	return Dictionary(
		title=Title("NUT Client"),
		help_text=Help("This rule can connect to a NUT server"),
		elements={
			"server_port": DictElement(
				required=True,
				parameter_form=Integer(
					title=Title("Port number"),
					prefill=DefaultValue(3493),
				),
			),
			"usv_name": DictElement(
				required=True,
				parameter_form=String(
					title=Title("USV name"),
				),
			),
			"username": DictElement(
				required=False,
				parameter_form=String(
					title=Title("Username"),
				)
			),
			"password": DictElement(
				required=False,
				parameter_form=Password(
					title=Title("Password"),
				),
			),
			"battery_crit_threshold": DictElement(
				required=True,
				parameter_form=Integer(
					title=Title("Battery Critical Threshold"),
					prefill=DefaultValue(20)
				),
			),
		}
	)

rule_spec_nut = ActiveCheck(
	title=Title("Check NUT (USV) service"),
	topic=Topic.APPLICATIONS,
	name="nut",
	parameter_form=_formspec
)
