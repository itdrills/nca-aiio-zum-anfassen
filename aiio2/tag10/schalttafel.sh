#!/bin/sh
# Schalttafel für ipmi_sim: ipmi_sim ruft dieses Programm so auf:
#   schalttafel.sh 0x20 get power        -> Antwort "power:0" oder "power:1"
#   schalttafel.sh 0x20 set power 1      -> Ofen einschalten (0 = ausschalten)
# Der Zustand steht in einer Datei, damit er einen Neustart von ipmi_sim übersteht.
ZUSTAND=/var/lib/ipmi_sim/ofen01/strom

case "$2 $3" in
  "get power") echo "power:$(cat $ZUSTAND 2>/dev/null || echo 0)" ;;
  "set power") echo "$4" > $ZUSTAND ;;
esac
exit 0
