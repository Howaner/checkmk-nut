#!/usr/bin/env python3

from cmk.server_side_calls.v1 import noop_parser, ActiveCheckConfig, ActiveCheckCommand

def _agent_arguments(params, host_config):
	args = [
		"--ip", str(host_config.primary_ip_config.address),
		"--port", str(params['server_port']),
		"--usv-name", str(params['usv_name']),
		"--crit-threshold", str(params['battery_crit_threshold'])
	]
	if "username" in params:
		args.append("--username")
		args.append(params["username"])
	if "password" in params:
		args.append("--password")
		args.append(params["password"],unsafe())

	service_description="NUT %s" % (str(params['usv_name']), )
	yield ActiveCheckCommand(service_description=service_description, command_arguments=args)

active_check_nut = ActiveCheckConfig(
	name="nut",
	parameter_parser=noop_parser,
	commands_function=_agent_arguments
)
