from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

class Firewall (object):
    def __init__ (self):
        core.openflow.addListeners(self)

    def _handle_ConnectionUp (self, event):
        # Rule 1: Block Host 3 (10.0.0.3) from reaching Host 4 (10.0.0.4)
        msg = of.ofp_flow_mod()
        msg.match.dl_type = 0x0800     # IPv4
        msg.match.nw_src = "10.0.0.3"
        msg.match.nw_dst = "10.0.0.4"
        # No actions = Drop
        event.connection.send(msg)
        log.info("Firewall Rule Installed: Blocking 10.0.0.3 -> 10.0.0.4")

        # Rule 2: Block Web Traffic (Port 80) to Host 4
        msg = of.ofp_flow_mod()
        msg.match.dl_type = 0x0800
        msg.match.nw_proto = 6         # TCP
        msg.match.tp_dst = 80          # Destination Port
        event.connection.send(msg)
        log.info("Firewall Rule Installed: Blocking TCP Port 80")

def launch ():
    core.registerNew(Firewall)
    # Also launch the forwarding.l2_learning module so non-blocked traffic works
  
